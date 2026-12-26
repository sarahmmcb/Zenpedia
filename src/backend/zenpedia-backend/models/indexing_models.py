import json
from pydantic import BaseModel

class TagData(BaseModel):
    """
    Information for a single tag assigned to an image during image analysis
    """
    tag: str
    index: int
    confidence: float

    def to_json_string(self):
        '''Converts the instance of this class to a JSON string'''
        return self.model_dump_json(indent=4)


class AnalysisResult(BaseModel):
    """
    Represents the tags assigned to an image when being analyzed by the vision model
    """
    tags: list[TagData]

class ImageMetaData(BaseModel):
    filepath: str
    filename: str
    tags: str # serialized json list of strings
    tag_data: str # serialized json list
    date_added: str
    web_url: str