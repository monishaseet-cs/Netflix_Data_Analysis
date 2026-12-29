
import pandas as pd

# Step 1: Load Netflix dataset
df = pd.read_csv("data/netflix_titles.csv")

print("Original Dataset Shape:", df.shape)

# Step 2: Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Step 3: Fill missing values
df["director"] = df["director"].fillna("Not Available")
df["cast"] = df["cast"].fillna("Not Available")
df["country"] = df["country"].fillna("Unknown")
df["date_added"] = df["date_added"].fillna("Not Available")
df["rating"] = df["rating"].fillna("Not Rated")
df["duration"] = df["duration"].fillna("Not Available")

# Step 4: Remove duplicate records
df = df.drop_duplicates()

# Step 5: Save cleaned dataset
df.to_csv("output/netflix_cleaned.csv", index=False)

print("\nData Cleaning Completed Successfully!")
print("Cleaned Dataset Shape:", df.shape)

print("\nRemaining Missing Values:")
print(df.isnull().sum())
