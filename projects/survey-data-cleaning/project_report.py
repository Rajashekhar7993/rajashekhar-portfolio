import pandas as pd

raw = pd.read_csv("survey_data.csv")
cleaned = pd.read_csv("cleaned_survey_data.csv")

raw_duplicates = int(raw.duplicated().sum())
clean_duplicates = int(cleaned.duplicated().sum())

raw_missing = int(raw.isnull().sum().sum())
clean_missing = int(cleaned.isnull().sum().sum())

print("===== PROJECT PERFORMANCE REPORT =====")

print("\nRAW DATA")
print("Total Rows:", len(raw))
print("Duplicates:", raw_duplicates)
print("Missing Values:", raw_missing)

print("\nCLEANED DATA")
print("Total Rows:", len(cleaned))
print("Duplicates:", clean_duplicates)
print("Missing Values:", clean_missing)

print("\nIMPROVEMENTS")
print("Duplicate Records Removed:", raw_duplicates - clean_duplicates)
print("Missing Values Handled:", raw_missing - clean_missing)

print("\nNote: Raw missing values are counted before duplicate removal.")
print("Project Report Generated Successfully!")
