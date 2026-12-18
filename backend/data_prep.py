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
LOCATION_NAME = "location name not found" 

####################################
# SECTION: Read file and read location name
####################################

# TODO: Read Data from file & Convert to df
#    Note: This may have to be redone to speak to the HTML interface API. For now, this is just reading from the current folder
raw_data_df = pd.read_csv(r"C:\dev\CAVR-FuzzyMatching\data\Sample Daily Contact Log - Union South.csv") 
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

    inquiry_list = each_row["All Inquiries"].split(", ")
    inquiry_count_list = []

    for inquiry in inquiry_list:
        # Check if the inquiry has a count in parentheses or at the end of the string
        count = 1  # Default count is 1
        if "(" in inquiry and ")" in inquiry:
            count_str = inquiry.split("(")[-1].split(")")[0]
            try:
                count = int(count_str)
            except ValueError:
                pass  # Keep default count if conversion fails
            inquiry = inquiry.split("(")[0].strip()  # Remove the count from the inquiry
        elif any(char.isdigit() for char in inquiry):
            # Check for counts at the end of the string (ex. "lost and found x2" or "wiscardx2")
            parts = inquiry.rsplit("x", 1)
            if len(parts) == 2:
                try:
                    count = int(parts[1])  # Get the number after 'x'
                    inquiry = parts[0].strip()  # Remove the count from the inquiry
                except ValueError:
                    pass  # Keep default count if conversion fails
        inquiry_count_list.append([inquiry, count])
    
    processed_df.at[index, "Inquiry Count List"] = str(inquiry_count_list)

# print(processed_df[["All Inquiries", "Inquiry Count List"]].tail(10))  # Print the first 10 rows for testing

# Creates/overwrite test-output.txt
with open(r"C:\dev\CAVR-FuzzyMatching\data\test-output.txt", "w", encoding="utf-8") as file:
    input_to_write = processed_df # this file will be exchanged often for testing purposes
    file.write(input_to_write.to_string()) 
    