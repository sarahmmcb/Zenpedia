from fastapi import FastAPI
from repository.image_query import get_images_semantic_search, get_images_by_tags
from models.api_models import SemanticSearchRequest, TagSearchRequest


# TODO: Pagination, model threshhold cutoffs

# Create FastAPI instance
app = FastAPI()

@app.post("/semantic_search")
def get_images_semantic(request: SemanticSearchRequest):
    return get_images_semantic_search(request)

# A simple POST endpoint
@app.post("/tag_search")
def greet_user(request: TagSearchRequest):
    return get_images_by_tags(request)