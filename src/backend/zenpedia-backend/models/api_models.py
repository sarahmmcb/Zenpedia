from pydantic import BaseModel
from models.indexing_models import TagData

class ImageResult(BaseModel):
    """
    Properties of an image returned by ChromaDB. Distance is how far away this image's
    embedding is from the query vector. Smaller distance = higher rank.
    """
    id: int
    embedding: object
    tags: list[TagData]
    filepath: str
    filename: str
    distance: float
    date_added: str
    web_url: str

class SemanticSearchRequest(BaseModel):
    query: str
    tags: list[str]
