import pandas as pd
import os

dataset_path = "/Users/hiravkadikar/Downloads/ml-32m"

def load_data():
    movies = pd.read_csv(os.path.join(dataset_path, "movies.csv"))
    ratings = pd.read_csv(os.path.join(dataset_path, "ratings.csv"))
    return movies, ratings

if __name__ == "__main__":
    movies, ratings = load_data()
    print(movies.head())
    print(ratings.head())