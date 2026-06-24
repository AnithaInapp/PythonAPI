from fastapi import FastAPI

from app.database import Base, engine
from app.routes.customer_routes import router as customer_router
from app.routes.file_routes import router as file_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Business Management API",
    description="Production-ready API for businesses",
    version="1.0.0"
)

app.include_router(customer_router)
app.include_router(file_router)


@app.get("/")
def home():
    return {
        "message": "Business Management API Running"
    }