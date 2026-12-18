![Python 3.11](https://img.shields.io/badge/Python-3.11-blue?logo=python&logoColor=white&color=blue)
![Pandas](https://img.shields.io/badge/Pandas-purple?logo=pandas&logoColor=white)
![RapidFuzz](https://img.shields.io/badge/RapidFuzz-blue)

# CAVR Fuzzy Buckets
#### sorting alorithm for UW Madison's Campus and Visitor Relations (CAVR) logged contacts

The purpose of this project is to count, sort, and display the inquiry data gathered by CAVR's front desk locations. 

## Project File Structure 
```cavr_fuzzy_buckets/
├── frontend/
│   ├── index.html            # HTML frontend for users
│   ├── styles.css            # Styles for frontend html
│   └── images/
│       └── fuzzy.png         # Image of badger logo
├── backend/
│   ├── data_prep.py          # Cleans user input data for sorting
│   └── fuzzy_sort.py         # Sorts input into designated buckets
├── data/                   
│   ├── cleaned_data.csv      # Cleaned data; data_prep.py output
│   ├── sorted_data.csv       # Sorted data; fuzzy_sort.py output
│   └── default_buckets.csv   # Default sorting buckets
├── README.md
└── .gitignore 
```

## Authorship

Name: Jayden Merrick 
Email: jaydenjmerrick@gmail.com

You may also request CAVR:
Email: askbucky@uwmad.wisc.edu