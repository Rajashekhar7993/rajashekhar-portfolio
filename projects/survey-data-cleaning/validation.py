import pandas as pd

df = pd.read_csv("cleaned_survey_data.csv")

print("--- FINAL DATA QUALITY REPORT ---")
print("\nDataset Shape:", df.shape)
print("\nDuplicate Rows:", df.duplicated().sum())
print("\nMissing Values:", df.isnull().sum().sum())

for column in ["Gender", "City", "Satisfaction"]:
    print(f"\n{column} Categories:")
    print(sorted(df[column].unique()))

print("\nValidation Completed!")
