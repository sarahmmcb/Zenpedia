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
            description=metadata['description'],
            tags=metadata['tags'],
            filepath=metadata['source'],
            filename=metadata['original_filename'],
            distance=distances[i]
        )

        results.append(result)

    results.sort(key=sort_criteria)

    return results

def sort_criteria(img_result: ImageResult):
    return img_result.distance