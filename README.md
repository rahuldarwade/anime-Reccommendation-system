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
