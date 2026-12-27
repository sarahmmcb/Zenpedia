import json
from models.api_models import ImageResult

def transform_results_semantic(db_result):
    results = []
    ids = db_result['ids'][0]
    metadatas = db_result['metadatas'][0]
    distances = db_result['distances'][0]
    for i in range(0, len(ids)):
        metadata = metadatas[i]
        result = ImageResult(
            id=ids[i],
            embedding=None,
            tags=metadata['tags'],
            tag_data=_convert_to_tag_data(metadata['tag_data']),
            filepath=metadata['filepath'],
            distance=distances[i],
            date_added=metadata['date_added'],
            web_url=metadata['web_url']
        )

        results.append(result)

    results.sort(key=_sort_criteria)

    return results

def transform_results_non_semantic(db_result):
    results = []
    ids = db_result['ids']
    print(f"*********************non semantic ids: {ids}")
    metadatas = db_result['metadatas']
    print(f"*********************non semantic metadatas: {metadatas}")
    for i in range(0, len(ids)):
        metadata = metadatas[i]
        result = ImageResult(
            id=ids[i],
            embedding=None,
            tags=metadata['tags'],
            tag_data=_convert_to_tag_data(metadata['tag_data']),
            filepath=metadata['filepath'],
            distance=0.0,
            date_added=metadata['date_added'],
            web_url=metadata['web_url']
        )

        results.append(result)

    results.sort(key=_sort_criteria_non_semantic)

    return results

def _sort_criteria(img_result: ImageResult):
    return img_result.distance

def _sort_criteria_non_semantic(img_result: ImageResult):
    return img_result.id

def _convert_to_tag_data(tag_metadata: str):
    parsed_data = json.loads(tag_metadata)
    parsed_tags = []
    for item in parsed_data:
        parsed_item = json.loads(item)
        parsed_tags.append(parsed_item)
    return parsed_tags