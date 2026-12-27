import chromadb
from dotenv import load_dotenv
from chromadb.utils.data_loaders import ImageLoader
from repository.result_transformer import transform_results_semantic, transform_results_non_semantic
from configuration.application_config import Config
from models.api_models import SemanticSearchRequest, TagSearchRequest

print("-- Initializing Multimodal Repository --")

# Load the HF_TOKEN env variable, not always needed, but prevents warnings
load_dotenv()
config = Config()

client = chromadb.PersistentClient(config.multimodal_repository_path)
image_loader = ImageLoader()
collection = client.get_collection(
    name=config.multimodal_collection,
)

def get_images_by_tags(request: TagSearchRequest):
    query_results = {}

    tag_filters = _build_tag_filter(request.tags)

    # .get returns results by ID or filters without similarity ranking
    if (tag_filters is None or len(tag_filters) == 0):
        query_results = collection.get()
    else:
        query_results = collection.get(
            where=_build_where_clause(tag_filters)
        )

    transformed_results = transform_results_non_semantic(query_results)

    for result in transformed_results:
        print(str(result.id) + ", " + str(result.distance))

    return transformed_results

def get_images_semantic_search(request: SemanticSearchRequest):
    query_results = {}

    tag_filters = _build_tag_filter(request.tags)

    # .query returns results using similarity ranking
    if (tag_filters is None or len(tag_filters) == 0):
        query_results = collection.query(
            query_texts=[request.query]
        )
    else:
        query_results = collection.query(
            query_texts=[request.query],
            where=_build_where_clause(tag_filters)
        )

    transformed_results = transform_results_semantic(query_results)

    for result in transformed_results:
        print(str(result.id) + ", " + str(result.distance))

    return transformed_results

def _build_tag_filter(request_tags: list[str]) -> list[object]:
    filters = []
    for tag in request_tags:
        filters.append(
            {"tags": {"$contains": tag}}
        )
    return filters

def _build_where_clause(tag_filters: list[object]):
    num_filters = len(tag_filters)

    if (num_filters == 0):
        return {}
    elif (num_filters == 1):
        return tag_filters[0]
    else:
        return {
                "$and": tag_filters
            }
