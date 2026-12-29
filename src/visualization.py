
import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
df = pd.read_csv("output/netflix_cleaned.csv")

# Chart 1: Movies vs TV Shows
content = df["type"].value_counts()

plt.figure(figsize=(7, 5))
plt.pie(content, labels=content.index, autopct="%1.1f%%",
        startangle=90)
plt.title("Netflix Movies vs TV Shows")
plt.savefig("output/chart1_content_type.png")
plt.show()


# Chart 2: Top 10 Countries
countries = df[df["country"] != "Unknown"]["country"].value_counts().head(10)

plt.figure(figsize=(10, 5))
countries.plot(kind="bar")
plt.title("Top 10 Countries on Netflix")
plt.xlabel("Country")
plt.ylabel("Number of Titles")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("output/chart2_countries.png")
plt.show()


# Chart 3: Content Release Year Trend
year_data = df["release_year"].value_counts().sort_index()

plt.figure(figsize=(10, 5))
plt.plot(year_data.index, year_data.values)
plt.title("Netflix Content Release Year Trend")
plt.xlabel("Release Year")
plt.ylabel("Number of Titles")
plt.grid(True)
plt.tight_layout()
plt.savefig("output/chart3_year_trend.png")
plt.show()


# Chart 4: Top 10 Ratings
ratings = df["rating"].value_counts().head(10)

plt.figure(figsize=(9, 5))
ratings.plot(kind="bar", color="orange")
plt.title("Top 10 Netflix Ratings")
plt.xlabel("Rating")
plt.ylabel("Number of Titles")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("output/chart4_ratings.png")
plt.show()


# Chart 5: Movie Duration Distribution
movies = df[df["type"] == "Movie"].copy()
duration = pd.to_numeric(
    movies["duration"].str.extract(r"(\d+)")[0],
    errors="coerce"
).dropna()

plt.figure(figsize=(9, 5))
plt.hist(duration, bins=20, edgecolor="black")
plt.title("Netflix Movie Duration Distribution")
plt.xlabel("Duration (Minutes)")
plt.ylabel("Number of Movies")
plt.tight_layout()
plt.savefig("output/chart5_duration.png")
plt.show()

print("All 5 Charts Created Successfully!")
