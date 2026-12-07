import json
import os
from contextlib import asynccontextmanager

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from google import genai

from controller import MovieController
from service import MovieService
from pathlib import Path
from fastapi.staticfiles import StaticFiles

load_dotenv()


class GeminiEmbeddingModel:
    def __init__(self):
        self.model = os.getenv("GEMINI_EMBEDDING_MODEL")
        if not self.model:
            raise RuntimeError("Set GEMINI_EMBEDDING_MODEL in .env")
        self.client = genai.Client()

    def embed(self, text):
        response = self.client.models.embed_content(
            model=self.model,
            contents=text,
        )
        return response.embeddings[0].values


class App:
    @staticmethod
    def main(embedding_model):
        json_mapper = json
        movieService = MovieService(embedding_model, json_mapper)
        movieService.initializeMovies()
        return MovieController(movieService)


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.controller = App.main(GeminiEmbeddingModel())
    yield


app = FastAPI(lifespan=lifespan)


@app.get("/movies")
def movies():
    return [
        {
            "title": movie.getTitle(),
            "poster": movie.getPoster(),
        }
        for movie in app.state.controller.getMovies()
    ]


@app.get("/search")
def search(query: str):
    matches = app.state.controller.search(query)
    return [
        {
            "title": match.getTitle(),
            "description": match.getDescription(),
            "match": match.getMatch(),
            "poster": match.getPoster(),
        }
        for match in matches
    ]


@app.get("/similar/{title}")
def similar_movies(title: str):
    try:
        matches = app.state.controller.similarMovies(title)
    except ValueError as error:
        raise HTTPException(status_code=404, detail=str(error)) from error

    return [
        {
            "title": match.getTitle(),
            "description": match.getDescription(),
            "match": match.getMatch(),
            "poster": match.getPoster(),
        }
        for match in matches
    ]

app.mount("/", StaticFiles(directory=Path(__file__).parent / "static", html=True), name="static")