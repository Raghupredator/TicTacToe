movies = [
    {"title": "Inception", "genres": ["Action", "Sci-Fi", "Thriller"]},
    {"title": "Titanic", "genres": ["Romance", "Drama"]},
    {"title": "Avatar", "genres": ["Action", "Adventure", "Sci-Fi"]},
    {"title": "Interstellar", "genres": ["Adventure", "Drama", "Sci-Fi"]},
    {"title": "The Notebook", "genres": ["Romance", "Drama"]},
    {"title": "Mad Max", "genres": ["Action", "Adventure"]},
]

all_genres = sorted(list({genre for movie in movies for genre in movie["genres"]}))

def movie_to_vector(movie):
    return [1 if genre in movie["genres"] else 0 for genre in all_genres]

def dot_product(v1, v2):
    return sum(x*y for x, y in zip(v1, v2))

def magnitude(v):
    return sum(x*x for x in v) ** 0.5

def cosine_similarity(v1, v2):
    mag1 = magnitude(v1)
    mag2 = magnitude(v2)
    if mag1 == 0 or mag2 == 0:
        return 0
    return dot_product(v1, v2) / (mag1 * mag2)

movie_vectors = [movie_to_vector(movie) for movie in movies]

def recommend_similar(movie_title, top_n=3):
    idx = next(i for i, movie in enumerate(movies) if movie["title"] == movie_title)
    target_vec = movie_vectors[idx]
    sim_scores = []
    for i, vec in enumerate(movie_vectors):
        if i == idx:
            continue
        sim = cosine_similarity(target_vec, vec)
        sim_scores.append((movies[i]["title"], sim))
    sim_scores.sort(key=lambda x: x[1], reverse=True)
    return sim_scores[:top_n]

result = recommend_similar("Inception", top_n=3)
print(f"Movies similar to 'Inception':")
for title, score in result:
    print(f"{title} (similarity: {score:.2f})")
