import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

file_path = r"C:\Users\manya\OneDrive\Documents\Netflix_dataset.xlsx"

try:
    df = pd.read_excel(file_path, engine='openpyxl')
    print("Excel file loaded successfully!")
except Exception as e:
    print("Excel read failed:", e)
    print("Trying to read as CSV instead...")
    try:
        df = pd.read_csv(file_path, encoding='latin1')
        print("CSV file loaded successfully!")
    except Exception as e2:
        print("CSV read also failed:", e2)
        raise SystemExit("Could not load dataset. Please check file format.")

df.columns = df.columns.str.strip().str.lower()

for col in ['country', 'director', 'cast', 'rating']:
    if col in df.columns:
        df[col].fillna('Unknown', inplace=True)

if 'date_added' in df.columns:
    df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')
    df['year_added'] = df['date_added'].dt.year
    print("'date_added' column processed successfully.")
else:
    df['year_added'] = None
    print(" 'date_added' column not found. Created 'year_added' column with None values.")

df.drop_duplicates(inplace=True)

if 'type' in df.columns:
    plt.figure(figsize=(6,5))
    sns.countplot(data=df, x='type', palette='viridis')
    plt.title("Distribution of Movies vs TV Shows")
    plt.xlabel("Type")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.show(block=True)
else:
    print("'type' column not found. Creating fallback graph.")
    plt.figure(figsize=(6,5))
    plt.bar(['Data'], [len(df)], color='skyblue')
    plt.title("Total Titles in Dataset")
    plt.ylabel("Count")
    plt.show(block=True)

if 'year_added' in df.columns and df['year_added'].notna().any():
    plt.figure(figsize=(10,6))
    df['year_added'].value_counts().sort_index().plot(kind='bar', color='coral')
    plt.title("Number of Titles Added Each Year")
    plt.xlabel("Year")
    plt.ylabel("Number of Titles")
    plt.tight_layout()
    plt.show(block=True)
else:
    print(" 'year_added' not available. Creating fallback year chart.")
    plt.figure(figsize=(6,5))
    sns.countplot(data=df, x='rating', order=df['rating'].value_counts().head(10).index, palette='coolwarm')
    plt.title("Top 10 Ratings Distribution")
    plt.xlabel("Rating")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.show(block=True)

if 'listed_in' in df.columns:
    df['listed_in'] = df['listed_in'].astype(str)
    genres = df['listed_in'].str.split(',').explode().str.strip()
    top_genres = genres.value_counts().head(10)

    plt.figure(figsize=(10,6))
    sns.barplot(x=top_genres.values, y=top_genres.index, palette='magma')
    plt.title("Top 10 Most Common Genres on Netflix")
    plt.xlabel("Number of Titles")
    plt.ylabel("Genre")
    plt.tight_layout()
    plt.show(block=True)
else:
    print("⚠ 'listed_in' column not found. Creating fallback genre chart.")
    plt.figure(figsize=(6,5))
    sns.countplot(data=df, x='country', order=df['country'].value_counts().head(10).index, palette='Set2')
    plt.title("Top 10 Countries (Fallback Chart)")
    plt.xlabel("Country")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.show(block=True)


print("\n Summary Insights ")
print(f"Total Titles: {len(df)}")

if 'type' in df.columns:
    print(f"Movies: {len(df[df['type'].str.lower() == 'movie'])}")
    print(f"TV Shows: {len(df[df['type'].str.lower() == 'tv show'])}")

if 'country' in df.columns:
    print("\nTop 5 Countries:\n", df['country'].value_counts().head(5))

if 'listed_in' in df.columns:
    print("\nTop 5 Genres:\n", df['listed_in'].value_counts().head(5))

print("\n Project Completed: Netflix Content Trends Analysis")