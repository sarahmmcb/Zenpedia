from pydantic import BaseModel

class ImageResult(BaseModel):
    """
    Properties of an image returned by ChromaDB. Distance is how far away this image's
    embedding is from the query vector. Smaller distance = higher rank.
    """
    id: int
    embedding: object
    description: str
    tags: list[str]
    filepath: str
    filename: str
    distance: float

