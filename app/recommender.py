import pandas as pd
import numpy as np
import os
from scipy.sparse import coo_matrix
import implicit

# Absolute paths to CSV files
data_path = "/Users/hiravkadikar/Documents/movie-recommendation-system/data"
movies_path = os.path.join(data_path, "movies.csv")
ratings_path = os.path.join(data_path, "ratings.csv")

# Load datasets directly
movies = pd.read_csv(movies_path)
ratings = pd.read_csv(ratings_path)

print(f"Movies loaded: {movies.shape}")
print(f"Ratings loaded: {ratings.shape}")

# Encode user and movie IDs
user_codes = ratings['userId'].astype("category").cat.codes
movie_codes = ratings['movieId'].astype("category").cat.codes

# Map to original IDs for later use
user_id_map = dict(enumerate(ratings['userId'].astype("category").cat.categories))
movie_id_map = dict(enumerate(ratings['movieId'].astype("category").cat.categories))

# Sparse item-user matrix for implicit ALS
interactions = coo_matrix((ratings['rating'], (movie_codes, user_codes)))

# Initialize ALS model
model = implicit.als.AlternatingLeastSquares(
    factors=50,
    regularization=0.1,
    iterations=20,
    use_gpu=False
)
print("Training ALS model...")
model.fit(interactions)
print("ALS model training complete.")

# Recommendation function
def recommend_movie(movie_title, n=5):
    # Find movie indices matching the title
    matches = movies['title'].str.contains(movie_title, case=False, na=False)
    if matches.sum() == 0:
        print(f"No movie found matching: {movie_title}")
        return []
    # Use the first matching movie
    movie_id = movies[matches].iloc[0]['movieId']
    # Find internal movie code correctly
    try:
        movie_idx = list(movie_id_map.keys())[list(movie_id_map.values()).index(movie_id)]
    except ValueError:
        print(f"Movie ID {movie_id} not found in model mapping.")
        return []

    print(f"Input movie '{movie_title}' has internal ALS index: {movie_idx}")

    # Get similar items including the input movie
    recs = model.similar_items(movie_idx, n + 10)  # Get more to ensure we have enough after filtering

    # ALS returns two arrays: [indices, scores]
    indices, scores = recs

    recommendations = []
    for i, score in zip(indices, scores):
        rec_movie_id = movie_id_map.get(i)
        if rec_movie_id == movie_id:  # skip the input movie itself
            continue
        rec_title = movies[movies['movieId'] == rec_movie_id]['title'].values
        if len(rec_title) > 0:
            recommendations.append((rec_title[0], score))
            if len(recommendations) >= n:  # Stop when we have enough recommendations
                break

    return recommendations[:n]  # ensure exactly n recommendations

# Test output
if __name__ == "__main__":
    print("Top recommendations for 'Inception':")
    recommendations = recommend_movie("Inception")
    for title, score in recommendations:
        print(f"{title} (score: {score})")