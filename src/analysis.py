
import pandas as pd
import numpy as np

# Load cleaned Netflix dataset
df = pd.read_csv("output/netflix_cleaned.csv")

# Total Movies and TV Shows
movies = (df["type"] == "Movie").sum()
tv_shows = (df["type"] == "TV Show").sum()

print("NETFLIX DATA ANALYSIS")
print("----------------------")

print("Total Content:", len(df))
print("Total Movies:", movies)
print("Total TV Shows:", tv_shows)

# NumPy Analysis
content = np.array([movies, tv_shows])

print("\nAverage Content:", np.mean(content))
print("Maximum Content:", np.max(content))
print("Minimum Content:", np.min(content))

# Content Percentage
print("\nMovies Percentage:", round((movies / len(df)) * 100, 2), "%")
print("TV Shows Percentage:", round((tv_shows / len(df)) * 100, 2), "%")

# Top 10 Countries
print("\nTop 10 Countries:")
print(df["country"].value_counts().head(10))
