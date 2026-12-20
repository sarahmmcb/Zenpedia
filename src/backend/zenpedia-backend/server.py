from fastapi import FastAPI
from image_query import get_image_by_query

# Create FastAPI instance
app = FastAPI()

# A simple GET endpoint
@app.get("/image_query")
def get_images_by_query(query: str):
    return get_image_by_query(query)

# A simple POST endpoint
@app.post("/greet_user")
def greet_user(name: str):
    return {"message": f"Hello, {name}"}