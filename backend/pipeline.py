"""
This script is intended to mediate the data pipeline for the CAVR fuzzy buckets project. It will import the user data from the frontend, clean it with data_prep.py, categorize it by month, then sort it into buckets with fuzzy_sort.py.

Requirements:
    - pandas
    - data_prep.py (for the cleaned data)
    - fuzzy_sort.py (for the fuzzy sorting logic)

Input: 
    - Raw CSV data from the frontend

Output:
    - A Dataframe with each inquiry sorted into overarching "buckets" for each month, and a summary of all inquiries 

Author: Jayden Merrick, jaydenjmerrick@gmail.com

"""
import pandas as pd
import calendar
import data_prep
import fuzzy_sort 

file = r"C:\dev\CAVR-FuzzyMatching\data\Sample Daily Contact Log - Union South.csv"

def run_pipeline(file):

    ####################################
    # SECTION: Clean the data
    # - Uses data_prep.py to clean the raw data from the frontend and prepare it for fuzzy sorting
    ####################################
    cleaned_daily_log = data_prep.prepare_data(file)

    #####################################
    # SECTION: Split each month into its own dataframe
    #####################################
    last_entry_month = "January"  # save the date of the last entry in case calednar throws an error
    monthly_prepped_dataframes = {}  # Dictionary to hold dataframes for each month

    for data_entry in cleaned_daily_log.to_dict(orient='records'):
        date = data_entry["Date\nm/dd"]

        try:
            month = calendar.month_name[int(date.split("/")[0])]  # Extract the month from the date
            last_entry_month = month  # Update the last entry's month
        except (Exception):
            month = last_entry_month  # Use the last entry's month if there's an error

        if month not in monthly_prepped_dataframes:
            monthly_prepped_dataframes[month] = []

        monthly_prepped_dataframes[month].append(data_entry)

    ####################################
    # SECTION: Fuzzy sort each month and save the results
    ####################################
    monthly_sorted_inquiries = {}  # Dictionary to hold sorted inquiries for each month

    for month in monthly_prepped_dataframes:
        monthly_sorted_inquiries[month] = fuzzy_sort.fuzzy_sort(pd.DataFrame(monthly_prepped_dataframes[month]))

    ####################################
    # SECTION: Create a "Total Summary" bucket that aggregates all months
    ####################################
    total_summary_dict = {}
    for month in monthly_sorted_inquiries:
        for bucket_name, (count, inquiries) in monthly_sorted_inquiries[month].items():
            if bucket_name not in total_summary_dict:
                total_summary_dict[bucket_name] = [0, []]
            total_summary_dict[bucket_name][0] += count
            total_summary_dict[bucket_name][1].extend(inquiries)

    monthly_sorted_inquiries["Total Summary"] = total_summary_dict

    with open(r"C:\dev\CAVR-FuzzyMatching\data\pipeline-output.csv", "w", encoding="utf-8") as file:
            input_to_write = pd.DataFrame(monthly_sorted_inquiries.items()) # this file will be exchanged often for testing purposes
            file.write(str(input_to_write))

    return monthly_sorted_inquiries  # Return the sorted inquiries dictionary for further use in other scripts

#running the entire pipeline
run_pipeline(file)
    
