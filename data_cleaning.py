
import pandas as pd
import numpy as np


df = pd.read_csv("data/netflix_titles.csv")

print("Original Dataset Shape:", df.shape)


df.drop_duplicates(inplace=True)


for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].str.strip()


columns_to_fill = [
    "director", "cast", "country",
    "rating", "date_added", "duration"
]

for col in columns_to_fill:
    df[col] = df[col].fillna("Unknown")


average_year = np.mean(df["release_year"])


print("\nData Cleaning Completed!")
print("Cleaned Dataset Shape:", df.shape)
print("Average Release Year:", round(average_year, 2))

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())


df.to_csv("output/netflix_cleaned.csv", index=False)

print("\nCleaned Dataset Saved Successfully!")

