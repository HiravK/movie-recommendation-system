# 🎬 Movie Recommendation System

A **Flask-based movie recommendation system** built using **collaborative filtering algorithms**.  
This project demonstrates how user-based and item-based collaborative filtering can be applied to generate personalized movie recommendations.  

---

## 🚀 Features

- 📊 **Collaborative Filtering Recommendation Engine**  
  - Analyzes user rating patterns to suggest similar movies.  
- 🌐 **Flask Web Application**  
  - User-friendly interface to search, rate, and receive recommendations.  
- 🛠 **Data Utilities**  
  - Preprocessing scripts for handling movie metadata and ratings.  
- 📂 **Lightweight Testing Dataset**  
  - A small sample dataset for quick local testing.  
- ⚡ **Scalable for Large Datasets**  
  - Compatible with the **MovieLens ML-32M dataset** (32 million ratings).  

---

## 🛠 Tech Stack

- **Backend**: Python, Flask  
- **ML/Recommendation**: Collaborative Filtering (User-User & Item-Item similarity)  
- **Data Handling**: Pandas, NumPy  
- **Visualization & Utilities**: Jupyter Notebooks for experiments  
- **Frontend (Basic)**: HTML, CSS (served via Flask templates)  

---

## ⚙️ Setup & Installation

1. **Clone the repository**:
```bash
git clone https://github.com/yourusername/movie-recommendation-system.git
cd movie-recommendation-system

	2.	Install dependencies:

pip install -r requirements.txt

	3.	Run the Flask application:

python app.py

	4.	Open in your browser:

http://127.0.0.1:5000/


⸻

📂 Data Description

The system uses movie metadata and user rating data to train the recommendation engine.
	•	data/movies.csv – Movie metadata (movieId, title, genres)
	•	data/ratings_sample.csv – Small sample dataset for local testing
	•	data/ratings.csv – Full ratings dataset (not included in repo due to large size)

📦 Full Dataset (MovieLens ML-32M)
	•	Name: MovieLens ML-32M
	•	Size: ~32 million ratings
	•	Source: GroupLens Research
	•	Direct download link: ml-32m.zip

👉 Place the downloaded dataset (ratings.csv and movies.csv) in the data/ folder before running in production mode.

⸻

🎯 Usage
	•	Start the Flask app (python app.py)
	•	Enter a movie or select preferences
	•	The system will compute recommendations based on collaborative filtering:
	•	User-based filtering – Finds similar users and recommends what they liked
	•	Item-based filtering – Finds similar movies based on rating patterns

⸻

📊 Example Workflow
	1.	User rates a few movies on the UI
	2.	Recommendation engine computes similarity scores
	3.	Returns top-N recommended movies tailored to the user

⸻

📌 Notes
	•	The MovieLens ML-32M dataset is ~800 MB+ and excluded from this repository.
	•	Use the included sample dataset for lightweight testing.
	•	For large-scale training and more accurate recommendations, download and use the full ML-32M dataset.

⸻

📖 References
	•	Dataset: MovieLens ML-32M
	•	Direct download: ml-32m.zip
	•	Research Group: GroupLens Research Lab

⸻

💡 This project was built as a learning experiment in recommendation systems, combining Flask with collaborative filtering on large-scale datasets.

---

This version:  
✔️ Includes **dataset name (ML-32M)** clearly.  
✔️ Adds both **homepage** and **direct download link**.  
✔️ Expands with **tech stack, workflow, data details, and references**.  
✔️ Ready for contributors, recruiters, or users to understand & run.  

Do you want me to also add a **diagram/flowchart** (recommendation pipeline: *User → Ratings → Collaborative Filtering → Recommended Movies*) inside the README for more clarity?
The full ratings dataset (`data/ratings.csv`) is not included in this repository due to its large size (800+ MB). For production use, you would need to download the complete dataset separately.
