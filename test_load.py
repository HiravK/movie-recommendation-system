import pandas as pd
import os
import sys

# Force unbuffered output
sys.stdout = open(sys.stdout.fileno(), mode='w', buffering=1, encoding=sys.stdout.encoding, closefd=False)

data_path = "/Users/hiravkadikar/Documents/movie-recommendation-system/data"

movies_path = os.path.join(data_path, "movies.csv")
ratings_path = os.path.join(data_path, "ratings.csv")

print("Checking if files exist...")
print("Movies file exists:", os.path.isfile(movies_path))
print("Ratings file exists:", os.path.isfile(ratings_path))
sys.stdout.flush()

try:
    print("Attempting to load movies CSV...")
    movies = pd.read_csv(movies_path)
    print("Movies CSV loaded.")
    print("Attempting to load ratings CSV...")
    ratings = pd.read_csv(ratings_path)
    print("Ratings CSV loaded.")
except Exception as e:
    print("Error loading CSVs:", e)
    sys.exit(1)

print("\nMovies DataFrame loaded successfully!")
print("Movies DataFrame shape:", movies.shape)
print("Ratings DataFrame loaded successfully!")
print("Ratings DataFrame shape:", ratings.shape)
sys.stdout.flush()

print("\nFirst 5 movies:")
print(movies.head())
sys.stdout.flush()

print("\nFirst 5 ratings:")
print(ratings.head())
sys.stdout.flush()