import os
import pandas as pd
from scipy.sparse import csr_matrix
from sklearn.metrics.pairwise import cosine_similarity

# -------------------------
# Load data
# -------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

anime = pd.read_csv(os.path.join(BASE_DIR, "anime.csv"), encoding="utf-8")
ratings = pd.read_csv(os.path.join(BASE_DIR, "rating.csv"), encoding="utf-8")

# -------------------------
# Clean ratings
# -------------------------
ratings = ratings[ratings["rating"] != -1]

# -------------------------
# Reduce size (important!)
# -------------------------
anime_counts = ratings["anime_id"].value_counts()
popular_anime = anime_counts[anime_counts >= 20].index
ratings = ratings[ratings["anime_id"].isin(popular_anime)]

user_counts = ratings["user_id"].value_counts()
active_users = user_counts[user_counts >= 5].index
ratings = ratings[ratings["user_id"].isin(active_users)]

# -------------------------
# Remove duplicate ratings
# -------------------------
ratings = ratings.groupby(
    ["user_id", "anime_id"], as_index=False
)["rating"].mean()

# -------------------------
# Create user-anime matrix
# -------------------------
user_anime_matrix = ratings.pivot(
    index="user_id",
    columns="anime_id",
    values="rating"
).fillna(0)

# -------------------------
# Sparse similarity
# -------------------------
user_anime_sparse = csr_matrix(user_anime_matrix.values)

anime_similarity = cosine_similarity(
    user_anime_sparse.T, dense_output=False
)

anime_similarity_df = pd.DataFrame(
    anime_similarity.toarray(),
    index=user_anime_matrix.columns,
    columns=user_anime_matrix.columns
)

# -------------------------
# Recommendation function (SAFE)
# -------------------------
def recommend_anime(anime_name, top_n=5):
    try:
        # Find anime_id
        anime_row = anime[anime["name"].str.lower() == anime_name.lower()]

        if anime_row.empty:
            return []

        anime_id = int(anime_row.iloc[0]["anime_id"])

        # 🔥 CRITICAL FIX: anime may not be in similarity matrix
        if anime_id not in anime_similarity_df.columns:
            return []

        sim_scores = anime_similarity_df[anime_id]

        similar_ids = (
            sim_scores.sort_values(ascending=False)
            .iloc[1 : top_n + 1]
            .index
        )

        result = anime[anime["anime_id"].isin(similar_ids)][
            ["name", "genre", "rating"]
        ]

        return result.to_dict(orient="records")

    except Exception:
        return []