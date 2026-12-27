
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create output folder if not available
os.makedirs("output", exist_ok=True)

# Load cleaned dataset
df = pd.read_csv("output/netflix_cleaned.csv")

sns.set_style("whitegrid")

print("Netflix Data Visualization Started!")

# GRAPH 1: Movies vs TV Shows
plt.figure(figsize=(7, 5))
sns.countplot(data=df, x="type")
plt.title("Movies vs TV Shows on Netflix")
plt.xlabel("Content Type")
plt.ylabel("Number of Titles")
plt.tight_layout()
plt.savefig("output/1_content_type.png")
plt.close()

print("Graph 1 Created!")

# GRAPH 2: Top 10 Countries
countries = df[df["country"] != "Unknown"]["country"].dropna()
countries = countries.str.split(", ").explode()
top_countries = countries.value_counts().head(10)

plt.figure(figsize=(10, 5))
sns.barplot(x=top_countries.values, y=top_countries.index)
plt.title("Top 10 Countries on Netflix")
plt.xlabel("Number of Titles")
plt.ylabel("Country")
plt.tight_layout()
plt.savefig("output/2_top_countries.png")
plt.close()

print("Graph 2 Created!")

# GRAPH 3: Top 10 Genres
genres = df["listed_in"].dropna().str.split(", ").explode()
top_genres = genres.value_counts().head(10)

plt.figure(figsize=(10, 5))
sns.barplot(x=top_genres.values, y=top_genres.index)
plt.title("Top 10 Netflix Genres")
plt.xlabel("Number of Titles")
plt.ylabel("Genre")
plt.tight_layout()
plt.savefig("output/3_top_genres.png")
plt.close()

print("Graph 3 Created!")

# GRAPH 4: Content Released by Year
year_data = df["release_year"].value_counts().sort_index()

plt.figure(figsize=(12, 5))
year_data.plot(kind="line")
plt.title("Netflix Content Released by Year")
plt.xlabel("Release Year")
plt.ylabel("Number of Titles")
plt.tight_layout()
plt.savefig("output/4_release_year.png")
plt.close()

print("Graph 4 Created!")

# GRAPH 5: Content Ratings
ratings = df["rating"].value_counts().head(10)

plt.figure(figsize=(10, 5))
sns.barplot(x=ratings.values, y=ratings.index)
plt.title("Top 10 Netflix Content Ratings")
plt.xlabel("Number of Titles")
plt.ylabel("Rating")
plt.tight_layout()
plt.savefig("output/5_ratings.png")
plt.close()

print("Graph 5 Created!")

print("\nAll 5 Graphs Created Successfully!")
