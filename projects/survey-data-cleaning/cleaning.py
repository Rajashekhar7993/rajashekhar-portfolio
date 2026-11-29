import pandas as pd

# 1. Load the raw dataset.
df = pd.read_csv("survey_data.csv")
print("Original rows:", len(df))

# 2. Remove exact duplicate rows.
df = df.drop_duplicates()
print("Rows after duplicate removal:", len(df))

# 3. Replace missing categorical answers with Unknown.
categorical_columns = ["Gender", "City", "Satisfaction"]

for column in categorical_columns:
    df[column] = df[column].fillna("Unknown")

# 4. Trim extra spaces and standardize capitalization.
for column in categorical_columns:
    df[column] = df[column].str.strip().str.title()

# 5. Save the cleaned dataset.
df.to_csv("cleaned_survey_data.csv", index=False)

print("\n--- CLEANED CATEGORY COUNTS ---")
for column in categorical_columns:
    print(f"\n{column}:")
    print(df[column].value_counts())

print("\nCleaned dataset saved successfully!")
print("Final rows:", len(df))
