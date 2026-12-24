import chromadb, sys
from dotenv import load_dotenv
from chromadb.utils.embedding_functions import OpenCLIPEmbeddingFunction
from chromadb.utils.data_loaders import ImageLoader
from repository.result_transformer import transform_results
from configuration.application_config import Config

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

def get_image_by_query(query: str):
    # .query returns results using similarity search
    query_results = collection.query(
       query_texts=[query]
    )

    transformed_results = transform_results(query_results)

    for result in transformed_results:
        print(str(result.id) + ", " + result.filename + ", " + str(result.distance))

    return transformed_results
