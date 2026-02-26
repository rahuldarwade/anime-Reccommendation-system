# Anime Recommendation System 🎌

A full-stack **Anime Recommendation System** built using **collaborative filtering** and **cosine similarity**, optimized for large datasets with **sparse matrices**, and deployed using **Flask**.

This project demonstrates real-world machine learning challenges such as data cleaning, scalability, memory optimization, and production-grade error handling.

---

## 🚀 Features

- 🔍 **Autocomplete anime search**
- 🤝 **Collaborative filtering** based recommendations
- ⚡ **Sparse matrix optimization** for large datasets
- 🧹 Handles **duplicate ratings** and missing data
- 🧠 Memory-efficient (works with 69k+ users)
- 🎨 Clean card-style UI (no images for simplicity)
- 🛡️ Safe error handling (no crashes on edge cases)

---

## 🧠 How It Works

1. Uses **user–anime ratings** to build a user-item matrix  
2. Converts the matrix to a **sparse representation** to save memory  
3. Computes **cosine similarity** between anime  
4. Recommends anime based on similarity scores  
5. Filters low-interaction users/anime for performance  
6. Handles missing or filtered anime IDs gracefully  

---

## 🛠️ Tech Stack

- **Python**
- **Flask**
- **Pandas**
- **Scikit-learn**
- **SciPy (Sparse Matrices)**
- **HTML / CSS / JavaScript (Jinja2 Templates)**

---

## 📂 Project Structure
Anime_recommender/
│
├── app.py # Flask application
├── model.py # Recommendation logic
├── templates/
│ └── index.html # Frontend UI
├── static/ # (Optional) CSS / JS
├── requirements.txt
└── README.md


---

## 📊 Dataset

- **Anime Recommendation Database**
- ~69,000 users
- ~9,000 anime
- Millions of ratings

> Dataset files are not included due to size.  
> You can download them from Kaggle and place them in the project root as:
> - `anime.csv`
> - `rating.csv`

---

## ▶️ How to Run Locally

### 1️⃣ Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/anime-recommendation-system.git
cd anime-recommendation-system
2️⃣ Create and activate virtual environment
python -m venv venv
venv\Scripts\activate   # Windows
3️⃣ Install dependencies
pip install -r requirements.txt
4️⃣ Add dataset files

Place:

anime.csv

rating.csv

in the project root directory.

5️⃣ Run the application
python app.py

Open browser and visit:

http://127.0.0.1:5000/
🧪 Example Use Case

Type "Naruto"

Autocomplete suggests titles

Submit → system recommends similar anime based on user behavior
