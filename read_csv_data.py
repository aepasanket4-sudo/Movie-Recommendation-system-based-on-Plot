import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


movie_data = pd.read_csv('movies.csv', nrows=5)

movie_data['merged_columns'] = movie_data['title'] + " " + movie_data['wiki_plot']

# Create a TfidfVectorizer object
vectorizer = TfidfVectorizer()

# Fit the vectorizer to the data and transform it into a TF-IDF matrix
tfidf_matrix = vectorizer.fit_transform(movie_data['merged_columns'])
tfidf_df = pd.DataFrame(tfidf_matrix.toarray(), columns=vectorizer.get_feature_names_out())


# Example usage
user_query = "German army and world war"
user_vec = vectorizer.transform([user_query])

cosine_sim = cosine_similarity(user_vec, tfidf_matrix).flatten()

# Get top 2 matches
top_indices = cosine_sim.argsort()[::-1][:1]

# Show top rows
top_rows = movie_data.iloc[top_indices]['merged_columns']
print(top_rows)