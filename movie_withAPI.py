# # 🎬 Movie Plot Search using OMDb API + Gradio UI

# import gradio as gr
# import requests
# import pandas as pd
# from sklearn.feature_extraction.text import TfidfVectorizer
# from sklearn.metrics.pairwise import cosine_similarity

# # 🔑 Get your API key from https://www.omdbapi.com/apikey.aspx
# API_KEY = "1059c6de"  # Replace this!

# # -------------------------------------------
# # 🔍 Fetch Movie Data from OMDb API
# # -------------------------------------------
# def fetch_movie_data(query):
#     """Fetch movie details for a given search query."""
#     url = f"https://www.omdbapi.com/?apikey={API_KEY}&s={query}"
#     response = requests.get(url)
#     data = response.json()

#     if "Search" not in data:
#         return pd.DataFrame(columns=["title", "genre", "plot", "poster", "rating"])

#     movies = []
#     for item in data["Search"]:
#         title = item["Title"]
#         details_url = f"https://www.omdbapi.com/?apikey={API_KEY}&t={title}&plot=full"
#         details = requests.get(details_url).json()

#         if details.get("Response") == "True":
#             movies.append({
#                 "title": details.get("Title", "Unknown"),
#                 "genre": details.get("Genre", "N/A"),
#                 "plot": details.get("Plot", "No plot available."),
#                 "poster": details.get("Poster", ""),
#                 "rating": details.get("imdbRating", "N/A")
#             })

#     return pd.DataFrame(movies)


# # -------------------------------------------
# # 🧠 Search and Similarity Function
# # -------------------------------------------
# def search_movie_plot(query, top_n=5):
#     movie_data = fetch_movie_data(query)
#     if movie_data.empty:
#         return "No relevant movies found.", None, None, None, None

#     movie_data["merged_columns"] = (
#         movie_data["title"] + " " + movie_data["genre"] + " " + movie_data["plot"]
#     )

#     vectorizer = TfidfVectorizer(stop_words="english", use_idf=True)
#     tfidf_matrix = vectorizer.fit_transform(movie_data["merged_columns"])
#     query_vec = vectorizer.transform([query])
#     similarity_scores = cosine_similarity(query_vec, tfidf_matrix).flatten()
#     sorted_indices = similarity_scores.argsort()[::-1][:top_n]

#     titles, genres, plots, posters, ratings = [], [], [], [], []

#     for idx in sorted_indices:
#         row = movie_data.iloc[idx]
#         titles.append(row["title"])
#         genres.append(row["genre"])
#         plots.append(row["plot"])
#         posters.append(row["poster"])
#         ratings.append(row["rating"])

#     return titles, genres, plots, posters, ratings


# # -------------------------------------------
# # 🎨 Gradio Interface
# # -------------------------------------------
# def display_results(query):
#     titles, genres, plots, posters, ratings = search_movie_plot(query)
#     if isinstance(titles, str):  # Error message case
#         return titles

#     # Generate display text
#     results = ""
#     for i in range(len(titles)):
#         results += f"### 🎬 {titles[i]}  \n"
#         results += f"**Genre:** {genres[i]}  \n"
#         results += f"**IMDb Rating:** ⭐ {ratings[i]}  \n\n"
#         results += f"**Plot:** {plots[i]}  \n\n"
#         if posters[i] and posters[i] != "N/A":
#             results += f"![Poster]({posters[i]})\n\n"
#         results += "---\n"

#     return results


# # -------------------------------------------
# # 💻 Build UI
# # -------------------------------------------
# with gr.Blocks(css="""
# #app-title {text-align:center; font-size:28px; color:#FF6F61; font-weight:bold;}
# .custom-input textarea {border-radius:12px; font-size:16px;}
# .custom-output {font-family: 'Poppins', sans-serif;}
# """) as demo:
#     gr.Markdown("## 🎥 Movie Plot Search (Live via OMDb API)", elem_id="app-title")

#     query = gr.Textbox(label="🔎 Search Movie", placeholder="Type movie name (e.g., Sholay, Dangal, Pathaan)", lines=1)
#     output = gr.Markdown(label="Results")

#     query.submit(display_results, inputs=query, outputs=output)

# # -------------------------------------------
# # 🚀 Launch
# # -------------------------------------------
# demo.launch()


# 🎬 Movie Plot Search using OMDb API + Gradio UI
# Shows Top Rated Movies First

# import gradio as gr
# import requests
# import pandas as pd

# # ✅ Your OMDb API Key
# API_KEY = "1059c6de"  # just the key, not the full URL

# # -------------------------------------------
# # 🔍 Fetch Movie Data
# # -------------------------------------------
# def fetch_movie_data(query):
#     url = f"https://www.omdbapi.com/?apikey={API_KEY}&s={query}"
#     response = requests.get(url)
#     data = response.json()

#     if "Search" not in data:
#         return pd.DataFrame(columns=["title", "genre", "plot", "poster", "rating"])

#     movies = []
#     for item in data["Search"]:
#         title = item["Title"]
#         details_url = f"https://www.omdbapi.com/?apikey={API_KEY}&t={title}&plot=full"
#         details = requests.get(details_url).json()

#         if details.get("Response") == "True":
#             rating = details.get("imdbRating", "N/A")
#             try:
#                 rating = float(rating)
#             except:
#                 rating = 0.0
#             movies.append({
#                 "title": details.get("Title", "Unknown"),
#                 "genre": details.get("Genre", "N/A"),
#                 "plot": details.get("Plot", "No plot available."),
#                 "poster": details.get("Poster", ""),
#                 "rating": rating
#             })

#     movie_df = pd.DataFrame(movies)
#     movie_df = movie_df.sort_values(by="rating", ascending=False)
#     return movie_df


# # -------------------------------------------
# # 🎨 Generate HTML Output
# # -------------------------------------------
# def display_results(query, top_n=5):
#     movie_data = fetch_movie_data(query)
#     if movie_data.empty:
#         return "<div class='no-results'>❌ No relevant movies found. Try another title!</div>"

#     movie_data = movie_data.head(top_n)
#     cards = ""

#     for _, row in movie_data.iterrows():
#         poster_html = f"<img src='{row['poster']}' alt='Poster'>" if row['poster'] and row['poster'] != 'N/A' else ""
#         cards += f"""
#         <div class='movie-card'>
#             {poster_html}
#             <div class='movie-info'>
#                 <h3>🎬 {row['title']}</h3>
#                 <p><b>Genre:</b> {row['genre']}</p>
#                 <p><b>IMDb Rating:</b> ⭐ {row['rating']}</p>
#                 <p class='plot'>{row['plot']}</p>
#             </div>
#         </div>
#         """

#     return f"<div class='movie-grid'>{cards}</div>"


# # -------------------------------------------
# # 🚀 Gradio Interface
# # -------------------------------------------
# with gr.Blocks(css="apiwithmovie.css") as demo:
#     gr.Markdown("## 🎥 Movie Plot Search (Top Rated)", elem_id="app-title")
#     gr.Markdown("Search any movie name and get its details, posters, and IMDb rating — beautifully styled 🎬", elem_id="description")

#     query = gr.Textbox(
#         label="🔎 Search Movie",
#         placeholder="Type movie name (e.g., Sholay, Dangal, Pathaan)",
#         lines=1
#     )
#     output = gr.HTML(label="Results")

#     query.submit(display_results, inputs=query, outputs=output)

# demo.launch(share=True)
import gradio as gr
import requests
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

API_KEY = "1059c6de"  # Replace with your valid OMDb API key

# -------------------------------------------
# 🔍 Fetch Movie Data from OMDb API
# -------------------------------------------
def fetch_movie_data(query):
    """Fetch multiple movie results based on user query."""
    url = f"https://www.omdbapi.com/?apikey={API_KEY}&s={query}"
    response = requests.get(url)
    data = response.json()

    if "Search" not in data:
        return pd.DataFrame(columns=["title", "genre", "plot", "poster", "rating"])

    movies = []
    for item in data["Search"]:
        title = item["Title"]
        # Get detailed info
        details_url = f"https://www.omdbapi.com/?apikey={API_KEY}&t={title}&plot=full"
        details = requests.get(details_url).json()
        if details.get("Response") == "True":
            rating = details.get("imdbRating", "N/A")
            try:
                rating = float(rating)
            except:
                rating = 0.0

            movies.append({
                "title": details.get("Title", "Unknown"),
                "genre": details.get("Genre", "N/A"),
                "plot": details.get("Plot", "No plot available."),
                "poster": details.get("Poster", ""),
                "rating": rating
            })
    return pd.DataFrame(movies)


# -------------------------------------------
# 🧠 NLP + Cosine Similarity Search
# -------------------------------------------
def search_movie_plot(query, top_n=5):
    movie_data = fetch_movie_data(query)
    if movie_data.empty:
        return "<div class='no-results'>❌ No relevant movies found. Try another keyword!</div>"

    # Combine text for semantic similarity
    movie_data["merged_columns"] = (
        movie_data["title"].fillna("") + " " +
        movie_data["genre"].fillna("") + " " +
        movie_data["plot"].fillna("")
    )

    # TF-IDF vectorization
    vectorizer = TfidfVectorizer(stop_words="english", use_idf=True)
    tfidf_matrix = vectorizer.fit_transform(movie_data["merged_columns"])

    # Query vector
    query_vec = vectorizer.transform([query])

    # Compute cosine similarity
    similarity_scores = cosine_similarity(query_vec, tfidf_matrix).flatten()

    # Combine with IMDb rating for smarter ranking
    movie_data["similarity"] = similarity_scores
    movie_data["combined_score"] = (
        0.7 * movie_data["similarity"] + 0.3 * (movie_data["rating"] / 10)
    )

    movie_data = movie_data.sort_values(by="combined_score", ascending=False).head(top_n)

    # Generate HTML cards
    cards = ""
    for _, row in movie_data.iterrows():
        poster_html = f"<img src='{row['poster']}' alt='Poster'>" if row['poster'] and row['poster'] != 'N/A' else ""
        cards += f"""
        <div class='movie-card'>
            {poster_html}
            <div class='movie-info'>
                <h3>🎬 {row['title']}</h3>
                <p><b>Genre:</b> {row['genre']}</p>
                <p><b>IMDb Rating:</b> ⭐ {row['rating']}</p>
                <p class='plot'>{row['plot']}</p>
            </div>
        </div>
        """
    return f"<div class='movie-grid'>{cards}</div>"


# -------------------------------------------
# 🎨 Gradio Interface
# -------------------------------------------
with gr.Blocks(css="style.css") as demo:
    gr.Markdown("## 🎥 Movie Plot Search (AI + OMDb + NLP)", elem_id="app-title")
    gr.Markdown("Type any movie title, theme, or story idea — and discover the most relevant films using NLP & similarity!", elem_id="description")

    query = gr.Textbox(
        label="🔎 Search Movie or Storyline",
        placeholder="Try 'time travel action', 'love and revenge', or 'Indian comedy'",
        lines=1
    )
    output = gr.HTML(label="Results")

    query.submit(search_movie_plot, inputs=query, outputs=output)

demo.launch(share=True)

