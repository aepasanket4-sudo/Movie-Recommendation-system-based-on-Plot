# from flask import Flask, render_template, request, jsonify
# import requests
# import pandas as pd
# from sklearn.feature_extraction.text import TfidfVectorizer
# from sklearn.metrics.pairwise import cosine_similarity

# app = Flask(__name__)

# API_KEY = "32a3122c"  # Replace with your OMDb API key


# def fetch_movie_data(query):
#     """Fetch multiple movie results from OMDb API (with pagination and duplicates removed)"""
#     movies = []
#     seen_titles = set()

#     for page in range(1, 4):  # Fetch first 3 pages for broader search
#         url = f"https://www.omdbapi.com/?apikey={API_KEY}&s={query}&page={page}"
#         response = requests.get(url)
#         data = response.json()

#         if "Search" not in data:
#             break

#         for item in data["Search"]:
#             title = item.get("Title")
#             if title in seen_titles:
#                 continue  # Skip duplicates
#             seen_titles.add(title)

#             details_url = f"https://www.omdbapi.com/?apikey={API_KEY}&t={title}&plot=full"
#             details = requests.get(details_url).json()

#             if details.get("Response") == "True" and details.get("Plot") not in [None, "N/A", ""]:
#                 rating = details.get("imdbRating", "0")
#                 try:
#                     rating = float(rating)
#                 except:
#                     rating = 0.0

#                 movies.append({
#                     "title": details.get("Title", "Unknown"),
#                     "genre": details.get("Genre", "N/A"),
#                     "plot": details.get("Plot", "No plot available."),
#                     "poster": details.get("Poster", ""),
#                     "rating": rating
#                 })

#     return pd.DataFrame(movies)


# @app.route('/')
# def index():
#     return render_template('index.html')


# @app.route('/search', methods=['POST'])
# def search():
#     query = request.form['query']
#     movie_data = fetch_movie_data(query)

#     if movie_data.empty:
#         return jsonify([])

#     # Merge text fields for vectorization
#     movie_data["merged_columns"] = (
#         movie_data["title"].fillna("") + " " +
#         movie_data["genre"].fillna("") + " " +
#         movie_data["plot"].fillna("")
#     )

#     # TF-IDF similarity on combined text
#     vectorizer = TfidfVectorizer(stop_words="english", use_idf=True)
#     tfidf_matrix = vectorizer.fit_transform(movie_data["merged_columns"])
#     query_vec = vectorizer.transform([query])
#     similarity_scores = cosine_similarity(query_vec, tfidf_matrix).flatten()

#     # Combine with IMDb rating for better ranking
#     movie_data["similarity"] = similarity_scores
#     movie_data["combined_score"] = (
#         0.7 * movie_data["similarity"] + 0.3 * (movie_data["rating"] / 10)
#     )

#     # Sort & return top 6 movies
#     movie_data = movie_data.sort_values(by="combined_score", ascending=False).head(6)

#     return jsonify(movie_data.to_dict(orient='records'))


# if __name__ == '__main__':
#     app.run(debug=True)


from flask import Flask, render_template, request, jsonify
import requests
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)
API_KEY = "32a3122c"  # your OMDb key

def fetch_movie_data(query):
    movies = []
    seen = set()
    for page in range(1, 4):
        params = {"apikey": API_KEY, "s": query, "page": page}
        resp = requests.get("https://www.omdbapi.com/", params=params)
        data = resp.json()
        if "Search" not in data: break
        for item in data["Search"]:
            title = item.get("Title")
            if not title or title in seen: continue
            seen.add(title)
            # fetch full details
            params2 = {"apikey": API_KEY, "t": title, "plot": "full"}
            d = requests.get("https://www.omdbapi.com/", params=params2).json()
            if d.get("Response") == "True" and d.get("Plot") not in [None, "N/A", ""]:
                try:
                    rating = float(d.get("imdbRating") or 0)
                except:
                    rating = 0.0
                movies.append({
                    "title": d.get("Title"),
                    "genre": d.get("Genre"),
                    "plot": d.get("Plot"),
                    "poster": d.get("Poster"),
                    "rating": rating
                })
    return pd.DataFrame(movies)

def fetch_movie_details(title):
    params = {"apikey": API_KEY, "t": title, "plot": "full"}
    r = requests.get("https://www.omdbapi.com/", params=params)
    data = r.json()
    return data if data.get("Response") == "True" else None

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/search', methods=['POST'])
def search():
    query = request.form.get('query', '').strip()
    if not query:
        return jsonify([])
    df = fetch_movie_data(query)
    if df.empty:
        return jsonify([])
    df["merged_columns"] = df["title"].fillna("") + " " + df["genre"].fillna("") + " " + df["plot"].fillna("")
    vect = TfidfVectorizer(stop_words="english")
    tfidf = vect.fit_transform(df["merged_columns"])
    qv = vect.transform([query])
    sims = cosine_similarity(qv, tfidf).flatten()
    df["similarity"] = sims
    df["combined_score"] = 0.7 * df["similarity"] + 0.3 * (df["rating"] / 10)
    df = df.sort_values("combined_score", ascending=False).head(6)
    return jsonify(df.to_dict(orient='records'))

@app.route('/movie/<title>')
def movie_detail(title):
    url = f"https://www.omdbapi.com/?apikey={API_KEY}&t={title}&plot=full"
    response = requests.get(url)
    data = response.json()

    if data.get("Response") == "False":
        return render_template('movie.html', movie=None)

    return render_template('movie.html', movie=data)


if __name__ == '__main__':
    app.run(debug=True)
