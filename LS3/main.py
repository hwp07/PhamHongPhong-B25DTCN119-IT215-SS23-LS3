from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from core.middleware import logging_middleware
from routes import auth, users, resources

app = FastAPI()

origins = [
    "http://localhost:3000",
    "http://localhost:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["Authorization", "Content-Type"],
)

app.middleware("http")(logging_middleware)

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(resources.router)

@app.get("/health", status_code=200)
def health_check():
    return {"status": "ok"}