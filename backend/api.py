from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware

from database import db
from queries import (
    find_movie,
    find_person,
    get_all_movies,
    get_all_people,
    get_movie_actors,
    get_movie_directors,
    get_movie_genres,
    get_movie_relationships,
    get_recommendations
)
app = FastAPI(
    title="MovieGraph API",
    description="API for querying the MovieGraph database",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
@app.exception_handler(Exception)
async def general_exception_handler(request: Request, exc: Exception):
    print(f"❌ Server error: {exc}")

    return JSONResponse(
        status_code=500,
        content={
            "error": "Internal server error",
            "message": "Something went wrong while processing your request."
        }
    )

@app.get("/")
def home():
    return {
        "message": "Welcome to MovieGraph API",
        "status": "running"
    }


@app.get("/movies")
def movies():
    return get_all_movies()


@app.get("/people")
def people():
    return get_all_people()


@app.get("/movies/{title}")
def movie(title: str):
    result = find_movie(title)

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Movie not found"
        )

    return result


@app.get("/movies/{title}/actors")
def movie_actors(title: str):
    result = get_movie_actors(title)

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Movie not found"
        )

    return result


@app.get("/movies/{title}/directors")
def movie_directors(title: str):
    result = get_movie_directors(title)

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Movie not found"
        )

    return result


@app.get("/people/{name}")
def person(name: str):
    result = find_person(name)

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Person not found"
        )

    return result
@app.get("/movies/{title}/genres")
def movie_genres(title: str):
    result = get_movie_genres(title)

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Movie not found"
        )

    return result
@app.get("/movies/{title}/relationships")
def movie_relationships(title: str):
    result = get_movie_relationships(title)

    if not result:
        raise HTTPException(
            status_code=404,
            detail="No relationships found"
        )

    return result
@app.get("/movies/{title}/recommendations")
def movie_recommendations(title: str):
    result = get_recommendations(title)

    return {
        "title": title,
        "recommendations": result
    }