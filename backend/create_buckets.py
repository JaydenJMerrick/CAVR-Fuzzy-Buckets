# The purpose of this file is to create the groupings df from the buckets csv. 
# Please note the below array will be turned into a CSV.
# Author: Jayden Merrick (jjmerrick@wisc.edu)

import csv

# Groupings array organization:
#   ["name_of_group",
#       ["keyword", "keyword_2", ...]] 
# Keywords are used to determine if data point is groupped into 
# the above category.
groupings = [
    ["Lost and Found",
     ["lost and found", "l&f", "l & f", "lost"]],

     ["Food and Drink",
      ["coffee", "food", "water fountain", "uber eats", "eat", "hungry", "waterfountain", "water station", "water"]],

      ["Wayfinding",
       ["wayfinding", "way finding"]],

       ["Hotel",
        ["hotel", "hotel desk", "luggage", "hotel parking"]],

        ["Commencement",
         ["commencement", "accessibility parking"]], # keep acc. parking in here?

         ["No Answer/Hangup/Wrong Number",
          ["no answer", "hangup", "hang-up", "hang up", "no response", "disconnected", "butt dial", "wrong number"]],

          ["Spam/Scam",
           ["spam", "scam", "scammer", "call center"]],

           ["Tours",
            ["cvp", "tour", "tours", "self-guided", "self guided"]],

            ["Wiscard Office",
             ["wiscard", "wiscard office"]],

             ["UW Directory",
              ["uwd", "directory", "uwda", "da search"]],

              ["Microwave",
               ["microwave"]],

               ["Building Manager",
                ["bm", "Building Manager", "room unlocked", "av", "unlock", "catering", "audio visual", "flyer", "poster", "tv", "tv schedule", "packer game", "badger game", "brewers game", "football", "basketball", "volleyball", "baseball", "soccer", "hockey", "health room"]],

                ["CESO",
                 ["ceso", "room reservation"]],

                 ["CESO",
                  ["ceso", "room reservation"]],

                  ["Hospital",
                   ["hospital", "uhs", "clinic", "uw health", "medical records"]],

                   ["Supplies",
                     ["printer", "paper", "stapler", "tape", "pen", "marker", "pencil", "tissue", "charger", "bandaid"]],

                     ["UW Departments",
                      ["bursars", "admissions", "housing", "doit", "transportation", "bus pass", "fin aid", "financial aid", "iss", "physical plant", "oar", "bookstore"]],

                      ["Union",
                       ["union south", "memorial union", "mu", "us", "south cantina", "prarie fire", "sett", "the sett", "rath", "hr", "membership", "badger market", "titu", "garage", "art gallery", "ticket booth", "info lab", "rathskeller", "bbq", "brat", "naan stop", "daily scoop", "strada", "carte", "ginger root", "credit union", "atm", "marquee", "badger bash", "terrace", "peets", "ping pong", "rock wall", "rock climbing", "piano", "bathroom", "restroom", "loading dock", "bowling"]],  

                ["Other",
                 ["other"]]
]

# Converting Array to CSV:

with open(r"C:\dev\CAVR-FuzzyMatching\data\groupings.csv", 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerows(groupings)

import os
#print(f"File saved to: {os.path.abspath('C:\Users\\jayde\OneDrive\Desktop\Random Projects\Fuzzy-Matching Project\groupings.csv')}")