from models import ImageResult

def transform_results(db_result):
    results = []
    ids = db_result['ids'][0]
    metadatas = db_result['metadatas'][0]
    distances = db_result['distances'][0]
    for i in range(0, len(ids)):
        metadata = metadatas[i]
        result = ImageResult(
            ids[i],
            None,
            metadata['description'],
            metadata['tags'],
            metadata['source'],
            metadata['original_filename'],
            distances[i]
        )

        results.append(result)

    results.sort(key=sort_criteria)

    return results

def sort_criteria(img_result: ImageResult):
    return img_result.distance