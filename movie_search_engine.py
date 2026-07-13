"""
Simple Movie Recommendation Script using TF-IDF and Cosine Similarity.

Reads a CSV file, merges selected columns into one text field,
and returns the top N matches for a given user query.
"""
import gradio as gr
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def load_movie_data(file_path: str, nrows: int = None) -> pd.DataFrame:
    """Load movie data from CSV."""
    return pd.read_csv(file_path, nrows=nrows)


def prepare_text_column(df: pd.DataFrame, col1: str, col2: str) -> pd.DataFrame:
    """Merge two text columns into one."""
    df["merged_columns"] = df[col1].fillna("") + " " + df[col2].fillna("")
    return df

def text_preprocessing(df: pd.DataFrame) -> pd.DataFrame:
    "Steps for text preprocessing"
    
    
    return df

def get_tfidf_matrix(text_series: pd.Series) -> tuple:
    """Fit TF-IDF on a text series and return vectorizer and matrix."""
    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(text_series)
    return vectorizer, tfidf_matrix


def recommend_movies(user_query: str, vectorizer: TfidfVectorizer,
                     tfidf_matrix, df: pd.DataFrame, top_n: int = 2) -> pd.DataFrame:
    """Return top N movies matching the user query."""
    user_vector = vectorizer.transform([user_query])
    similarity_scores = cosine_similarity(user_vector, tfidf_matrix).flatten()
    top_indices = similarity_scores.argsort()[::-1][:top_n]
    return df.iloc[top_indices]


if __name__ == "__main__":
    # Configuration
    FILE_PATH = "movies.csv"
    NROWS_TO_READ = 5
    QUERY = "German army and world war"
    TOP_RESULTS = 2

    # Load and prepare data
    movie_df = load_movie_data(FILE_PATH, nrows=NROWS_TO_READ)
    movie_df = prepare_text_column(movie_df, "title", "wiki_plot")
    
    #movie_df = text_preprocessing(movie_df)

    # TF-IDF processing
    tfidf_vectorizer, tfidf_matrix = get_tfidf_matrix(movie_df["merged_columns"])

    # Get recommendations
    recommendations = recommend_movies(
        QUERY, tfidf_vectorizer, tfidf_matrix, movie_df, TOP_RESULTS
    )
# ================= GRADIO INTEGRATION =================

def gradio_recommend_ui(user_query, top_n):
    """
    This function ONLY calls your existing logic.
    No internal code is changed.
    """
    results = recommend_movies(
        user_query,
        tfidf_vectorizer,
        tfidf_matrix,
        movie_df,
        top_n
    )
    return results


# Launch Gradio app
interface = gr.Interface(
    fn=gradio_recommend_ui,
    inputs=[
        gr.Textbox(
            label="Enter Movie Plot / Keywords",
            placeholder="e.g. German army and world war"
        ),
        gr.Number(
            value=2,
            label="Top N Results",
            precision=0
        )
    ],
    outputs=gr.Dataframe(),
    title="Movie Recommendation System (TF-IDF)",
    description="Uses the SAME backend code with Gradio UI"
)

interface.launch(share=True)
