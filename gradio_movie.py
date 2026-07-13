import gradio as gr
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

# Assume these are already created
# movie_df → DataFrame with 'title' and 'wiki_plot'
# vectorizer → your fitted TfidfVectorizer
# tfidf_matrix → your TF-IDF matrix for all rows

# Example placeholders (replace with your actual objects)
movie_data = pd.read_csv('movies.csv')
movie_data = movie_data.dropna()

movie_data['merged_columns'] = movie_data['title'] + " - " + movie_data['genre'] + "\n" + movie_data['wiki_plot'] 

from sklearn.feature_extraction.text import TfidfVectorizer
vectorizer = TfidfVectorizer(stop_words="english",use_idf=True)
tfidf_matrix = vectorizer.fit_transform(movie_data["merged_columns"])


def search_movie_plot(query, top_n=5):
    """Return the plots of the top N most similar movies with non-zero similarity."""
    query_vec = vectorizer.transform([query])
    similarity_scores = cosine_similarity(query_vec, tfidf_matrix).flatten()
    
    # Get indices sorted by similarity (highest first)
    sorted_indices = similarity_scores.argsort()[::-1]
    
    results = []
    count = 0
    for idx in sorted_indices:
        score = similarity_scores[idx]
        if score == 0.0:
            continue  # Skip zero similarity
        title = movie_data.iloc[idx]["title"]
        genre = movie_data.iloc[idx]["genre"]
        plot = movie_data.iloc[idx]["wiki_plot"]
        results.append(f"🎬 **{title}** ({genre})\nSimilarity: {score:.2f}\n{plot}\n")
        count += 1
        if count >= top_n:
            break  # Stop after top_n non-zero results
    
    if not results:
        return "No relevant matches found. Try a different keyword or phrase."
    
    return "\n---\n".join(results)

with open("style.css", "r") as f:
    custom_css = f.read()
# Gradio UI
with gr.Blocks(css=custom_css) as demo:
    gr.Markdown("## 🎬 Movie Plot Search", elem_id="app-title")
    
    query_input = gr.Textbox(label="Enter search text", placeholder="Type and press Enter", elem_classes="custom-input")
    plot_output = gr.Textbox(label="Top Matching Plots", lines=20, elem_classes="custom-output")
    
    # Trigger search and show multiple results
    query_input.submit(fn=search_movie_plot, inputs=query_input, outputs=plot_output)
    
demo.launch(share=True)
# import gradio as gr
# import pandas as pd
# from sklearn.metrics.pairwise import cosine_similarity
# from sklearn.feature_extraction.text import TfidfVectorizer
# import os

# # Load CSV
# movie_data = pd.read_csv('bollywood_movies.csv').dropna()
# movie_data['merged_columns'] = movie_data['title'] + " " + movie_data['genre'] + " " + movie_data['wiki_plot']

# vectorizer = TfidfVectorizer(stop_words="english")
# tfidf_matrix = vectorizer.fit_transform(movie_data["merged_columns"])

# def search_movie_plot(query, top_n=5):
#     query_vec = vectorizer.transform([query])
#     similarity_scores = cosine_similarity(query_vec, tfidf_matrix).flatten()
#     sorted_indices = similarity_scores.argsort()[::-1]

#     results_text = []
#     results_images = []
#     count = 0

#     for idx in sorted_indices:
#         score = similarity_scores[idx]
#         if score == 0.0:
#             continue

#         title = movie_data.iloc[idx]["title"]
#         genre = movie_data.iloc[idx]["genre"]
#         plot = movie_data.iloc[idx]["wiki_plot"]
#         poster = movie_data.iloc[idx]["Posters"]

#         # Check if poster file exists
#         if os.path.exists(poster) or poster.startswith("http"):
#             results_images.append(poster)
#         else:
#             results_images.append(None)  # placeholder if missing

#         results_text.append(f"🎬 **{title}** ({genre})\nSimilarity: {score:.2f}\n{plot}\n")

#         count += 1
#         if count >= top_n:
#             break

#     if not results_text:
#         return "No matches found.", []

#     return "\n---\n".join(results_text), results_images

# # Gradio UI
# with gr.Blocks() as demo:
#     gr.Markdown("## 🎬 Bollywood Movie Search with Posters")
#     query_input = gr.Textbox(label="Enter search text")
#     plot_output = gr.Textbox(label="Movie Plots", lines=15)
#     poster_gallery = gr.Gallery(label="Movie Posters").style(grid=[2], height="auto")

#     query_input.submit(fn=search_movie_plot, inputs=query_input, outputs=[plot_output, poster_gallery])

# demo.launch(share=True)

