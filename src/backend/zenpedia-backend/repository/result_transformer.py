import json
from models.api_models import ImageResult

def transform_results(db_result):
    results = []
    ids = db_result['ids'][0]
    metadatas = db_result['metadatas'][0]
    distances = db_result['distances'][0]
    for i in range(0, len(ids)):
        metadata = metadatas[i]
        result = ImageResult(
            id=ids[i],
            embedding=None,
            tags=_convert_to_tag_data(metadata['tags']),
            filepath=metadata['filepath'],
            filename=metadata['filename'],
            distance=distances[i],
            date_added=metadata['date_added'],
            web_url=metadata['web_url']
        )

        results.append(result)

    results.sort(key=sort_criteria)

    return results

def sort_criteria(img_result: ImageResult):
    return img_result.distance

def _convert_to_tag_data(tag_metadata: str):
    parsed_data = json.loads(tag_metadata)
    parsed_tags = []
    for item in parsed_data:
        parsed_item = json.loads(item)
        parsed_tags.append(parsed_item)
    return parsed_tags