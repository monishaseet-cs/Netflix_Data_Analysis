
import pandas as pd


df = pd.read_csv("data/netflix_titles.csv")

print("Original Dataset Shape:", df.shape)


print("\nMissing Values:")
print(df.isnull().sum())


df["director"] = df["director"].fillna("Not Available")
df["cast"] = df["cast"].fillna("Not Available")
df["country"] = df["country"].fillna("Unknown")
df["date_added"] = df["date_added"].fillna("Not Available")
df["rating"] = df["rating"].fillna("Not Rated")
df["duration"] = df["duration"].fillna("Not Available")


df = df.drop_duplicates()


df.to_csv("output/netflix_cleaned.csv", index=False)

print("\nData Cleaning Completed Successfully!")
print("Cleaned Dataset Shape:", df.shape)

print("\nRemaining Missing Values:")
print(df.isnull().sum())
