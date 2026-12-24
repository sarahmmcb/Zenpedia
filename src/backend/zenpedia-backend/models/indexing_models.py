import json
from pydantic import BaseModel
from typing import List

class TagData(BaseModel):
    """
    Information for a single tag assigned to an image during image analysis
    """
    tag: str
    index: int
    confidence: float

    def to_json(self):
        '''Converts the instance of this class to a JSON string'''
        return json.dumps(self, default=lambda o: o.__dict__, indent=4)


class AnalysisResult(BaseModel):
    """
    Represents the tags assigned to an image when being analyzed by the vision model
    """
    tags: List[TagData]