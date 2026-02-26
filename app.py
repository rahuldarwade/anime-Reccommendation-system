from flask import Flask, render_template, request, jsonify
from model import recommend_anime, anime

app = Flask(__name__)

# Create list of anime names for autocomplete
anime_names = anime['name'].dropna().unique().tolist()

@app.route("/", methods=["GET", "POST"])
def home():
    recommendations = []
    if request.method == "POST":
        anime_name = request.form.get("anime_name", "")
        if anime_name:
            recommendations = recommend_anime(anime_name, top_n=5)
    return render_template("index.html", recommendations=recommendations)

@app.route("/autocomplete")
def autocomplete():
    query = request.args.get("q", "").lower()
    suggestions = [name for name in anime_names if query in name.lower()]
    return jsonify(suggestions[:10])

if __name__ == "__main__":
    app.run(debug=True)