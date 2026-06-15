from fastapi import FastAPI
from app.database import Base, engine
from app.routers import products

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Product CRUD API", version="1.0.0")
app.include_router(products.router)


@app.get("/health", tags=["health"])
def health():
    return {"status": "ok"}
