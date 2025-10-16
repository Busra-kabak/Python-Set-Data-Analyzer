# Python Set Analysis Project: Exploring Data Relationships

## Project Goal (Why I Built This)
I created this project as a practical demonstration of my ability to analyze complex relationships between two distinct data lists using **Python's Set data structure**. It serves as solid proof of my understanding of core Python logic and fundamental data comparison techniques.

## Analysis Methods and Key Takeaways
Here are the essential Set operations I worked with and what they mean in a real-world context:

* **Finding the Common Ground (.intersection()):**
    * **What I Do:** I compare two lists to instantly find the members that exist in **both groups**. (e.g., "Who follows both User A and User B?")

* **Discovering the Uniques (.difference()):**
    * **What I Do:** I quickly pull out the items that belong to one list but are definitely not in the other. (e.g., "Members unique only to Group A.")

* **Bringing Everything Together (.union()):**
    * **What I Do:** I automatically remove any duplicate records to create one clean list of **all unique members** from both sources. (e.g., "The total unique member count of both lists.")

* **Seeing the Net Difference (.symmetric_difference()):**
    * **What I Do:** I aggregate all items that are non-shared (A-only items + B-only items) into one list, showing everything *except* the common overlap.

* **Quick Boolean Checks (.isdisjoint(), .issubset()):**
    * I check whether the two lists have **zero common members** at all (True/False).
    * I verify if one list is entirely **contained within** the other.

* **Dynamic Searching:**
    * I included an `input()` function to make the data **interactive**, allowing a user to search for a specific item in real-time.

## Project Files
* `https://github.com/Busra-kabak/Python-Set-Data-Analyzer/blob/main/set_analysis.py`: The clean, documented Python code that drives the entire analysis.
* `https://github.com/Busra-kabak/Python-Set-Data-Analyzer/blob/main/set-_analysis.ipynp` : The Jupyter Notebook file showing visual steps and cell outputs of the analysis.

## Connect with Me:
* **LinkedIn:** [www.linkedin.com/in/büşra-kabak-0b179938a]
