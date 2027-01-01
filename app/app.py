from fastapi import FastAPI , HTTPException
from app.schemas import PostCreate , PostResponse
from app.db import Post, create_db_and_tables, get_async_session
from sqlalchemy.ext.asyncio import AsyncSession
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app:FastAPI):
     await create_db_and_tables()
     yield

app = FastAPI()

textpost = {
    1: {"title": "FIRST POST", "date": "2026-01-01", "content": "Welcome to my blog!"},
    2: {"title": "Learning Python", "date": "2026-01-02", "content": "Today I started learning Python."},
    3: {"title": "My First API", "date": "2026-01-03", "content": "I created my first API with FastAPI."},
    4: {"title": "What Is a Route?", "date": "2026-01-04", "content": "A route connects a request to a function."},
    5: {"title": "GET Requests", "date": "2026-01-05", "content": "A GET request asks for information."},
    6: {"title": "POST Requests", "date": "2026-01-06", "content": "A POST request sends information to a server."},
    7: {"title": "Python Dictionaries", "date": "2026-01-07", "content": "Dictionaries store data as keys and values."},
    8: {"title": "Understanding JSON", "date": "2026-01-08", "content": "JSON is a format used to share data."},
    9: {"title": "Using Pydantic", "date": "2026-01-09", "content": "Pydantic helps check and organize data."},
    10: {"title": "Testing My API", "date": "2026-01-10", "content": "I tested my API using the docs page."},

    11: {"title": "Path Parameters", "date": "2026-01-11", "content": "A path parameter is a value inside a URL path."},
    12: {"title": "Query Parameters", "date": "2026-01-12", "content": "Query parameters add information to a URL."},
    13: {"title": "My First Function", "date": "2026-01-13", "content": "A function performs a task."},
    14: {"title": "Python Variables", "date": "2026-01-14", "content": "Variables give names to values."},
    15: {"title": "Working with Strings", "date": "2026-01-15", "content": "A string is text in Python."},
    16: {"title": "Working with Numbers", "date": "2026-01-16", "content": "Python can work with integers and decimals."},
    17: {"title": "What Is a Server?", "date": "2026-01-17", "content": "A server receives requests and sends responses."},
    18: {"title": "What Is a Client?", "date": "2026-01-18", "content": "A client sends requests to a server."},
    19: {"title": "HTTP Basics", "date": "2026-01-19", "content": "HTTP provides rules for sending requests and responses."},
    20: {"title": "Status Code 200", "date": "2026-01-20", "content": "A 200 status code means the request succeeded."},

    21: {"title": "Status Code 404", "date": "2026-01-21", "content": "A 404 status code means something was not found."},
    22: {"title": "Status Code 422", "date": "2026-01-22", "content": "A 422 error can mean the provided data is invalid."},
    23: {"title": "Using uv", "date": "2026-01-23", "content": "uv helps manage Python projects and packages."},
    24: {"title": "Installing Packages", "date": "2026-01-24", "content": "Packages add useful tools to a project."},
    25: {"title": "Virtual Environments", "date": "2026-01-25", "content": "A virtual environment keeps project packages separate."},
    26: {"title": "Starting Uvicorn", "date": "2026-01-26", "content": "Uvicorn runs the FastAPI application."},
    27: {"title": "Saving My Code", "date": "2026-01-27", "content": "I save my files after making changes."},
    28: {"title": "Learning Git", "date": "2026-01-28", "content": "Git keeps track of changes to my code."},
    29: {"title": "Using GitHub", "date": "2026-01-29", "content": "GitHub stores Git repositories online."},
    30: {"title": "My First Commit", "date": "2026-01-30", "content": "A commit saves a snapshot of my changes."},

    31: {"title": "Environment Variables", "date": "2026-01-31", "content": "Environment variables store configuration values."},
    32: {"title": "Protecting Secrets", "date": "2026-02-01", "content": "Secret keys should not be uploaded publicly."},
    33: {"title": "Using SQLite", "date": "2026-02-02", "content": "SQLite is a small database stored in a file."},
    34: {"title": "What Is a Database?", "date": "2026-02-03", "content": "A database stores and organizes information."},
    35: {"title": "Creating a Post", "date": "2026-02-04", "content": "An API can receive data for a new post."},
    36: {"title": "Reading a Post", "date": "2026-02-05", "content": "A GET request can retrieve a post."},
    37: {"title": "Updating a Post", "date": "2026-02-06", "content": "An API can change an existing post."},
    38: {"title": "Deleting a Post", "date": "2026-02-07", "content": "An API can remove a post."},
    39: {"title": "Practicing FastAPI", "date": "2026-02-08", "content": "Practice helps me understand routes and functions."},
    40: {"title": "My Next Project", "date": "2026-02-09", "content": "I will keep building and learning."}
}# @app.get("/hello-world")
# def hello_world():
#     return {"message" : "Hello World"} 
@app.get("/post")
def get_posts(limit: int = 5):
    return dict(list(textpost.items())[:limit])

@app.get("/post/{id}")
def post(id: int):
    if id not in textpost:
        raise HTTPException(status_code=404 , detail="ID NOT FOUND")
    return textpost.get(id)

@app.post("/post")
def create_post(post:PostCreate) -> PostResponse:
        newpost = {"title" : post.title, "content":post.content}
        textpost[max(textpost.keys())+1] = newpost
        return newpost 
