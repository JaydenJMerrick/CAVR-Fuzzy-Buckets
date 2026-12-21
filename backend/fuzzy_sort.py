"""
This script is intended to perform the RapidFuzz algorithm on the cleaned data from data_prep.py.

Requirements:
    - pandas
    - rapidfuzz
    - data_prep.py (for the cleaned data)

Input: 
    - The cleaned DataFrame from data_prep.py

Output:
    - A Dataframe with each inquiry sorted into overarching "buckets" along with the date. 
    Example: ['Lost and Found', [['1/1', 'l&f', 3], ['1/3', 'lost and f', 1], ['1/4', 'l&f', 2]]

Author: Jayden Merrick, jaydenjmerrick@gmail.com

"""
from rapidfuzz import fuzz, process
import pandas as pd
import data_prep 
import ast

def fuzzy_sort(processed_df):

    ####################################
    # SECTION: Getting the prepared data from data_prep.py and buckets list
    ####################################

    # processed_df = data_prep.processed_df # removed when defining function
    buckets_df = pd.read_csv(r'C:\dev\CAVR-FuzzyMatching\data\groupings.csv', header=None).values.tolist()

    ####################################
    # SECTION: Creating array for sorted inquiries
    # This will be returned at the end of this program. 
    # The result should look something like [buckets_name, count, [inquiry, inquiry, inquiry]]
    ####################################

    sorted_inquiries = {}  # Dictionary to store sorted inquiries by bucket name
    for bucket in buckets_df:
        sorted_inquiries[bucket[0]] = [0, []]  # Initialize each bucket with count 0 and empty list of inquiries
        

    ####################################
    # SECTION: Fuzzy matching and sorting
    # This section will iterate through the 'Inquiry Count List' in proccessed_df and compare each entry to the groupings.csv
    ####################################


    for inquiry_and_count_array in processed_df['Inquiry Count List']:
        inquiry_and_count_array = ast.literal_eval(inquiry_and_count_array) #Turns the string "['wiscard', 3] into a list
        for item in inquiry_and_count_array:
            inquiry = item[0] # this is the inquiry text (ex. "wiscard")
            count = item[1]  # this is the count of the inquiry (ex. 3)

            most_similar_bucket_name = "Other" # Default bucket name if no match is found
            max_similarity = 80.0  # Default similarity threshold
            # Iterate through each bucket item to compare to current inquiry
            for bucket in buckets_df:
                bucket_name = bucket[0]
                keywords = ast.literal_eval(bucket[1])
                for keyword in keywords:
                    similarity = fuzz.partial_ratio(inquiry, keyword)
                    if (similarity > 80.0) and (similarity > max_similarity):   # Adjust the threshold as needed
                        # saving the most similar bucket name and the max similarity score
                        most_similar_bucket_name = bucket_name
                        max_similarity = similarity 

            sorted_inquiries[most_similar_bucket_name][0] += count
            sorted_inquiries[most_similar_bucket_name][1].append(inquiry)

    ####################################
    # SECTION: Sum all inquiry counts for each bucket
    # This section will create a new bucket called "Total Inquiries" which will sum all the inquiries from each bucket.
    ####################################

    total_inquiries_count = sum(bucket[0] for bucket in sorted_inquiries.values()) # iterates through each buckets total (bucket[0]) and sums them together
    sorted_inquiries["Total Inquiries"] = [total_inquiries_count, []]  # add the total inquiries count to the sorted_inquiries dictionary with an empty list for inquiries

    # print(sorted_inquiries["Microwave"])  # For testing purposes, print the sorted inquiries for the "microwave" bucket
    with open(r"C:\dev\CAVR-FuzzyMatching\data\test-final-output.csv", "w", encoding="utf-8") as file:
        input_to_write = pd.DataFrame(sorted_inquiries.items(), columns=["Bucket Name", "Count and Inquiries"]) # this file will be exchanged often for testing purposes
        file.write(str(input_to_write))

    return sorted_inquiries  # Return the sorted inquiries dictionary for further use in other scripts