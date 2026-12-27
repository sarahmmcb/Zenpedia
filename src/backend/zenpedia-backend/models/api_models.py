from pydantic import BaseModel
from models.indexing_models import TagData

class ImageResult(BaseModel):
    """
    Properties of an image returned by ChromaDB. Distance is how far away this image's
    embedding is from the query vector. Smaller distance = higher rank.
    """
    id: str
    embedding: object
    tags: list[str]
    tag_data: list[TagData]
    filepath: str
    distance: float
    date_added: str
    web_url: str

class SemanticSearchRequest(BaseModel):
    query: str = None
    tags: list[str] = []

class TagSearchRequest(BaseModel):
    tags: list[str] = []
