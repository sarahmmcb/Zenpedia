from pydantic import BaseModel
from typing import List

class TagData(BaseModel):
    """
    Information for a single tag assigned to an image during image analysis
    """
    tag: str
    index: int
    confidence: float


class AnalysisResult(BaseModel):
    """
    Represents the tags assigned to an image when being analyzed by the vision model
    """
    tags: List[TagData]