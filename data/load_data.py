import pandas as pd
import os

def load_data(use_sample=True):
    """
    Load movie and ratings data.
    
    Args:
        use_sample (bool): If True, use sample data. If False, use full dataset.
    
    Returns:
        tuple: (movies_df, ratings_df)
    """
    # Get the directory of this script
    script_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Load movies data
    movies_path = os.path.join(script_dir, "movies.csv")
    movies = pd.read_csv(movies_path)
    
    # Load ratings data
    if use_sample:
        ratings_path = os.path.join(script_dir, "ratings_sample.csv")
    else:
        ratings_path = os.path.join(script_dir, "ratings.csv")
    
    if os.path.exists(ratings_path):
        ratings = pd.read_csv(ratings_path)
    else:
        print(f"Warning: {ratings_path} not found. Using sample data instead.")
        ratings_path = os.path.join(script_dir, "ratings_sample.csv")
        ratings = pd.read_csv(ratings_path)
    
    return movies, ratings

if __name__ == "__main__":
    movies, ratings = load_data()
    print(movies.head())
    print(ratings.head())