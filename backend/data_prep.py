"""
This script is intended to prepare data from the csv file of the CAVR daily log. 

Requirements:
    - pandas
    - Daily Log CSV file

Input: 
    - The Daily Log CSV file

Output:
    - A Dataframe with the cleaned and processed data from the Daily Log CSV file.

Author: Jayden Merrick, jaydenjmerrick@gmail.com

"""
import pandas as pd

# Global variable for the Location Name
# The program will attempt to extract the location name
# LOCATION_NAME = "location name not found" 

def prepare_data(file_path):
    ####################################
    # SECTION: Read file and read location name
    ####################################

    # TODO: Read Data from file & Convert to df
    #    Note: This may have to be redone to speak to the HTML interface API. For now, this is just reading from the current folder
    raw_data_df = pd.read_csv(file_path) 
    # raw_data_df = pd.read_csv("Daily Contact Log -- Testing.csv") # for testing :P


    # TODO: Implement search for the building (Union South? Memorial? Disco?)
    LOCATION_NAME = raw_data_df.columns[0] # Simple find - is it in the beginning column? column[0]


    ####################################
    # SECTION: Cleaning data with pandas
    # - Removes empty rows and columns
    # - Selects only necessary columns
    # - Lowercases all text and removes whitespace
    ####################################

    # Removes unnecessary columns and rows: only the rows with the date, count(s), calls, in-person, and/or email 
    processed_df = raw_data_df.iloc[2:, [0,3,4,6,7]].dropna(how="all").iloc[:-1]  # TODO: These are magic numbers hardcoded in. Will eventually need to be changed to a more dynamic way of finding the correct columns.
    processed_df.columns = processed_df.iloc[0]
    processed_df = processed_df[1:]  # Removes the first row, which is now the header

    # print(processed_df.iloc[:10, :]) # for tests

    # Removes all whitespace & lowercase everything
    processed_df = processed_df.map(lambda x: x.strip().lower() if isinstance(x, str) else x) 

    ####################################
    # SECTION: Combining data columns with pandas
    # - Combines the total number of calls and contacts into a single column
    ####################################

    # Combines all columns with inquiry data. Email & in-person, Calls & in-person
    processed_df["All Inquiries"] = (processed_df["Call Themes"].fillna('') + ", " + processed_df["Question Themes"].fillna('')).str.strip(', ')

    # Combines all inquiry count data. 
    calls_count = pd.to_numeric(processed_df['Total # of Calls'], errors='coerce').fillna(0)
    contact_count = pd.to_numeric(processed_df['Total # of Contacts'], errors='coerce').fillna(0)

    # Sums the reported count
    processed_df["Total Count"] =  calls_count + contact_count 

    ####################################
    # SECTION: Adding in-line counts to each data point & adding inquiry date
    # Ex. inquiry from 11/2 "wayfinding (2)" turns into ["11/2", ["wayfinding", 2]]
    # - Handles differing formats of counts, such as (2x), (x2), ( 2), x2, etc...
    ####################################

    # Goes through each row's "All Inquiries" column and separate the data points and count
    for index, each_row in processed_df.iterrows():

        inquiry_list = each_row["All Inquiries"].split(",")
        inquiry_count_list = []

        for inquiry in inquiry_list:
            letters = [] # List to store valid letters from the inquiry
            numbers = [] # List to store numbers from the inquiry

            # enumerates the inquiry and checks each character.
            for i, char in enumerate(inquiry):

                # Checks if character is a digit
                if char.isdigit():
                    numbers.append(char)

                # Checks if character is an invalid letter such as parentheses
                #   Note: The decision was made to remove parathese for a better fuzzy match.
                elif char == "(" or char == ")":
                    continue

                # Check if character is 'x' and if it is preceded or followed by a number
                elif char.lower() == 'x':
                    number_before_x = i - 1 >= 0 and inquiry[i - 1].isdigit()
                    number_after_x = i + 1 < len(inquiry) and inquiry[i + 1].isdigit()
                    if (number_before_x or number_after_x):
                        continue

                # Character must be a valid letter, so we add it to the letters list
                else:
                    letters.append(char)

            inquiry = ''.join(letters).strip() # combines the letters back into a string 
            count = int(''.join(numbers)) if numbers else 1 # combines the numbers back into a string and converts to int, defaulting to 1 if no number is found

            if count > 100:
                count = 1 # If the count is greater than 100, it is likely an error, so we default to 1

            inquiry_count_list.append([inquiry, count])

        # Adds the complete inquiry and count list to the dataframe in a new column called "Inquiry Count List"
        processed_df.at[index, "Inquiry Count List"] = str(inquiry_count_list)

    # print(processed_df[["All Inquiries", "Inquiry Count List"]].tail(10))  # Print the first 10 rows for testing

    # Creates/overwrite test-output.txt
    with open(r"C:\dev\CAVR-FuzzyMatching\data\test-output.txt", "w", encoding="utf-8") as file:
        input_to_write = processed_df # this file will be exchanged often for testing purposes
        file.write(input_to_write.to_string()) 
        
    return processed_df