
import pandas as pd
import numpy as np


df = pd.read_csv("output/netflix_cleaned.csv")


movies = (df["type"] == "Movie").sum()
tv_shows = (df["type"] == "TV Show").sum()

print("NETFLIX DATA ANALYSIS")
print("----------------------")

print("Total Content:", len(df))
print("Total Movies:", movies)
print("Total TV Shows:", tv_shows)


content = np.array([movies, tv_shows])

print("\nAverage Content:", np.mean(content))
print("Maximum Content:", np.max(content))
print("Minimum Content:", np.min(content))


print("\nMovies Percentage:", round((movies / len(df)) * 100, 2), "%")
print("TV Shows Percentage:", round((tv_shows / len(df)) * 100, 2), "%")


print("\nTop 10 Countries:")
print(df["country"].value_counts().head(10))
