# Movie Recommendation System

A Flask-based movie recommendation system using collaborative filtering algorithms.

## Features

- Movie recommendation engine using collaborative filtering
- Flask web application
- Data loading and preprocessing utilities
- Sample dataset for testing

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
python app.py
```

## Data

- `data/movies.csv`: Movie metadata
- `data/ratings_sample.csv`: Sample user ratings (for testing)
- `data/ratings.csv`: Full ratings dataset (not included in repo due to size)

## Usage

The application provides movie recommendations based on user preferences using collaborative filtering techniques.

## Note

The full ratings dataset (`data/ratings.csv`) is not included in this repository due to its large size (800+ MB). For production use, you would need to download the complete dataset separately.
