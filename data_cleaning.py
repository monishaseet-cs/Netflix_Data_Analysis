
import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv("data/netflix_titles.csv")

print("Original Dataset Shape:", df.shape)

# Remove duplicates
df.drop_duplicates(inplace=True)

# Clean text columns
for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].str.strip()

# Handle missing values
columns_to_fill = [
    "director", "cast", "country",
    "rating", "date_added", "duration"
]

for col in columns_to_fill:
    df[col] = df[col].fillna("Unknown")

# NumPy analysis
average_year = np.mean(df["release_year"])

# Display results
print("\nData Cleaning Completed!")
print("Cleaned Dataset Shape:", df.shape)
print("Average Release Year:", round(average_year, 2))

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# Save cleaned dataset
df.to_csv("output/netflix_cleaned.csv", index=False)

print("\nCleaned Dataset Saved Successfully!")

