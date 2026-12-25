import chromadb
from dotenv import load_dotenv
from chromadb.utils.embedding_functions import OpenCLIPEmbeddingFunction
from chromadb.utils.data_loaders import ImageLoader
from repository.result_transformer import transform_results
from configuration.application_config import Config
from models.api_models import SemanticSearchRequest

print("-- Initializing Multimodal Repository --")

# Load the HF_TOKEN env variable, not always needed, but prevents warnings
load_dotenv()
config = Config()

client = chromadb.PersistentClient(config.multimodal_repository_path)
image_loader = ImageLoader()
collection = client.get_collection(
    name=config.multimodal_collection,
)

def get_image_by_tag(tag: str):
    # .get returns results by ID or filters without similarity ranking
    query_results = collection.get(
        include=['documents', 'metadatas', 'uris'],
        where={'tags': {"$contains": tag}}
    )

    print(query_results)

def get_images_semantic_search(request: SemanticSearchRequest):
    # .query returns results using similarity search
    query_results = {}

    tag_filters = _build_tag_filter(request.tags)
    num_filters = len(tag_filters)

    if (num_filters == 0):
        query_results = collection.query(
            query_texts=[request.query]
        )
    elif (num_filters == 1):
        query_results = collection.query(
            query_texts=[request.query],
            where=tag_filters[0]
        )
    else:
        query_results = collection.query(
            query_texts=[request.query],
            where={
                "$and": tag_filters
            }
        )        

    transformed_results = transform_results(query_results)

    for result in transformed_results:
        print(str(result.id) + ", " + result.filename + ", " + str(result.distance))

    return transformed_results

def _build_tag_filter(request_tags: list[str]):
    filters = []
    for tag in request_tags:
        filters.append(
            {"tags": {"$contains": tag}}
        )
    return filters