import math
from pathlib import Path

from model.Movie import Movie
from model.Movie_data import MovieData
from model.Movie_Match import MovieMatch


class MovieService:
    def __init__(self, embedding_model, json_mapper):
        self.embeddingModel = embedding_model
        self.jsonMapper = json_mapper
        self.moviesEmbedding = []

    def initializeMovies(self):
        resource = (
            Path(__file__).resolve().parents[0]
            / "resources"
            / "movies.json"
        )

        input_stream = resource.open("r", encoding="utf-8")

        movie_data_list = [
            MovieData(movie_data["title"], movie_data["description"], movie_data["poster"])
            for movie_data in self.jsonMapper.load(input_stream)
        ]

        for movie_data in movie_data_list:
            embedding = self.embeddingModel.embed(
                movie_data.getDescription()
            )

            movie = Movie(
                movie_data.getTitle(),
                movie_data.getDescription(),
                movie_data.getPoster(),
                embedding,
            )

            self.moviesEmbedding.append(movie)

        input_stream.close()

        print(
            str(len(self.moviesEmbedding))
            + " movies loaded with embeddings."
        )

        for movie in self.moviesEmbedding:
            print(movie.getEmbedding())

    def search(self, query):
        user_query_embedding = self.embeddingModel.embed(query)

        matches = []

        for movie in self.moviesEmbedding:
            similarity = self.cosineSimilarity(
                user_query_embedding,
                movie.getEmbedding(),
            )

            match = MovieMatch(
                movie.getTitle(),
                movie.getDescription(),
                similarity,
                movie.getPoster(),
            )

            matches.append(match)

        self.sortBySimilarity(matches)

        return self.topKMatches(matches, 3)

    def getMovies(self):
        return self.moviesEmbedding

    def similarMovies(self, title):
        selected_movie = self.findMovie(title)
        matches = []

        for movie in self.moviesEmbedding:
            if movie.getTitle().lower() == title.lower():
                continue

            similarity = self.cosineSimilarity(
                selected_movie.getEmbedding(),
                movie.getEmbedding(),
            )

            match = MovieMatch(
                movie.getTitle(),
                movie.getDescription(),            
                similarity,
                movie.getPoster(),
            )

            matches.append(match)

        self.sortBySimilarity(matches)
        return self.topKMatches(matches, 3)

    def findMovie(self, title):
        for movie in self.moviesEmbedding:
            if movie.getTitle().lower() == title.lower():
                return movie

        raise ValueError("Movie not found: " + title)

    def cosineSimilarity(self, a, b):
        dot_product = 0.0
        norm_a = 0.0
        norm_b = 0.0

        for i in range(len(a)):
            dot_product += a[i] * b[i]
            norm_a += a[i] * a[i]
            norm_b += b[i] * b[i]

        if norm_a == 0 or norm_b == 0:
            return 0.0

        return dot_product / (math.sqrt(norm_a) * math.sqrt(norm_b))

    def sortBySimilarity(self, matches):
        matches.sort(key=lambda match: match.getMatch(), reverse=True)

    def topKMatches(self, matches, limit):
        top_matches = []

        number_of_matches = min(limit, len(matches))

        for i in range(number_of_matches):
            top_matches.append(matches[i])

        return top_matches