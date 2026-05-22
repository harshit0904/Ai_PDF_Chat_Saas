from fastapi import FastAPI

from .database import Base,engine
from .routers import auth_routes, pdf_routes

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Ai PDF Chat SAAS")

app.include_router(auth_routes.router)
app.include_router(pdf_routes.router)

@app.get("/")
def home():
     return {"message": "AI PDF Chat SaaS Running"}