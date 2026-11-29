import numpy as np
import pandas as pd

# Make the generated dataset reproducible.
np.random.seed(42)

data = {
    "Response_ID": range(1, 10001),
    "Age": np.random.randint(18, 60, 10000),
    "Gender": np.random.choice(
        ["Male", "Female", "male", "FEMALE", None], 10000
    ),
    "City": np.random.choice(
        ["Hyderabad", "Mumbai", "Delhi", "Chennai", None], 10000
    ),
    "Satisfaction": np.random.choice(
        ["Satisfied", "Neutral", "Unsatisfied", None], 10000
    ),
    "Rating": np.random.randint(1, 6, 10000),
}

df = pd.DataFrame(data)

# Add 100 duplicate rows to simulate a common data-quality issue.
df = pd.concat([df, df.iloc[:100]], ignore_index=True)

df.to_csv("survey_data.csv", index=False)

print("Dataset created successfully!")
print("Total rows:", len(df))
print(df.head())
