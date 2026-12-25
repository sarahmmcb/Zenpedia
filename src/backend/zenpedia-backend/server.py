from fastapi import FastAPI
from repository.image_query import get_images_semantic_search
from models.api_models import SemanticSearchRequest

# Create FastAPI instance
app = FastAPI()

@app.post("/image_semantic")
def get_images_semantic(request: SemanticSearchRequest):
    return get_images_semantic_search(request)

# A simple POST endpoint
@app.post("/greet_user")
def greet_user(name: str):
    return {"message": f"Hello, {name}"}