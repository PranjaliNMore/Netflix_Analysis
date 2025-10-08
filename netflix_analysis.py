# ------------------------------------------------------------
# 🎬 Netflix Content Trends Analysis
# ------------------------------------------------------------

# ✅ Import required libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter
import itertools

# Set default styles for plots
sns.set(style="whitegrid")
plt.rcParams["figure.figsize"] = (10, 5)

# ------------------------------------------------------------
# 1️⃣ Load Dataset
# ------------------------------------------------------------
# Replace with your dataset path
df = pd.read_csv("netflix.csv")

# View first few rows
print("First 5 Rows:\n", df.head(), "\n")
print("Dataset Shape:", df.shape, "\n")
print("Column Names:", df.columns.tolist(), "\n")

# ------------------------------------------------------------
# 2️⃣ Data Preprocessing
# ------------------------------------------------------------

# Clean column names (remove spaces)
df.columns = df.columns.str.strip()

# Check missing values
print("Missing Values:\n", df.isnull().sum(), "\n")

# Convert 'Release Date' to datetime
df['Release_Date'] = pd.to_datetime(df['Release_Date'], errors='coerce')

# Extract Year for analysis
df['Year'] = df['Release_Date'].dt.year

# Drop rows with missing Year
df = df.dropna(subset=['Year'])

# Replace missing values in important columns
df['Country'] = df['Country'].fillna('Unknown')
df['Type'] = df['Type'].fillna('Unknown')
df['Rating'] = df['Rating'].fillna('Not Rated')

# Verify cleaning
print("After Preprocessing:\n", df.info(), "\n")

# ------------------------------------------------------------
# 3️⃣ Exploratory Data Analysis (EDA)
# ------------------------------------------------------------

# Basic descriptive statistics
print("Descriptive Stats:\n", df.describe(include='all').T, "\n")

# Unique values in Category
print("Unique Categories:", df['Category'].unique(), "\n")

# Number of unique countries and genres
print("Unique Countries:", df['Country'].nunique())
print("Unique Genres:", df['Type'].nunique(), "\n")

# ------------------------------------------------------------
# 4️⃣ Visualization: Movies vs TV Shows Over Time
# ------------------------------------------------------------
movies_vs_shows = df.groupby(['Year', 'Category']).size().reset_index(name='Count')

plt.figure(figsize=(12, 6))
sns.lineplot(data=movies_vs_shows, x='Year', y='Count', hue='Category', marker='o')
plt.title("Movies vs TV Shows Over the Years")
plt.xlabel("Year")
plt.ylabel("Number of Titles Released")
plt.legend(title='Category')
plt.show()

# ------------------------------------------------------------
# 5️⃣ Visualization: Top Genres on Netflix
# ------------------------------------------------------------
genres = df['Type'].dropna().apply(lambda x: [g.strip() for g in x.split(',')])
flat_genres = list(itertools.chain.from_iterable(genres))
genre_counts = pd.DataFrame(Counter(flat_genres).most_common(10), columns=['Genre', 'Count'])

plt.figure(figsize=(10, 5))
sns.barplot(data=genre_counts, x='Genre', y='Count', palette='viridis')
plt.title("Top 10 Most Common Genres on Netflix")
plt.xticks(rotation=45)
plt.show()

# ------------------------------------------------------------
# 6️⃣ Visualization: Top Content-Producing Countries
# ------------------------------------------------------------
countries = df['Country'].dropna().apply(lambda x: [c.strip() for c in x.split(',')])
flat_countries = list(itertools.chain.from_iterable(countries))
country_counts = pd.DataFrame(Counter(flat_countries).most_common(10), columns=['Country', 'Count'])

plt.figure(figsize=(10, 5))
sns.barplot(data=country_counts, x='Country', y='Count', palette='crest')
plt.title("Top 10 Countries Producing Netflix Content")
plt.xticks(rotation=45)
plt.show()

# ------------------------------------------------------------
# 7️⃣ Filtering and Querying Examples
# ------------------------------------------------------------

# Filter by specific country (e.g., United States)
usa_content = df[df['Country'].str.contains('United States', case=False, na=False)]
print("Number of Titles from USA:", len(usa_content))

# Filter by category (Movies only)
movies_only = df[df['Category'] == 'Movie']
print("Number of Movies:", len(movies_only))

# Filter by year (e.g., after 2015)
recent_releases = df[df['Year'] >= 2015]
print("Titles Released After 2015:", len(recent_releases))

# Filter by rating (e.g., TV-MA)
tv_ma_content = df[df['Rating'] == 'TV-MA']
print("Number of TV-MA Titles:", len(tv_ma_content))

# ------------------------------------------------------------
# 8️⃣ Summary Insights
# ------------------------------------------------------------
print("\n📊 Summary Insights:")
print(f"- Total titles analyzed: {len(df)}")
print(f"- Top Genre: {genre_counts.iloc[0,0]}")
print(f"- Top Country: {country_counts.iloc[0,0]}")
print(f"- Earliest Release Year: {int(df['Year'].min())}, Latest: {int(df['Year'].max())}")
