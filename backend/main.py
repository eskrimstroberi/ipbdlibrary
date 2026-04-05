from fastapi import FastAPI
from database import engine
import models
from routers import authors, books, members, borrowings

app = FastAPI()

models.Base.metadata.create_all(bind=engine)

app.include_router(authors.router)
app.include_router(books.router)
app.include_router(members.router)
app.include_router(borrowings.router)

@app.get("/")
def root():
    return {"message": "Library System API 🚀"}