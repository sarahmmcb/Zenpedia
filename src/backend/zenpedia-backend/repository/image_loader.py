import chromadb
import os, json
from datetime import datetime, timezone
from chromadb.utils.embedding_functions import OpenCLIPEmbeddingFunction
from chromadb.utils.data_loaders import ImageLoader
from chromadb.api import CreateCollectionConfiguration
from chromadb.api.collection_configuration import CreateHNSWConfiguration
from dotenv import load_dotenv
from configuration.application_config import Config
from models.indexing_models import TagData, ImageMetaData

print("-- Initializing Multimodal Repository --")

# Load the HF_TOKEN env variable, not always needed, but prevents warnings
load_dotenv()
config = Config()

# Load the OpenCLIP model. If not cached, will pull from HuggingFace Hub
ef = OpenCLIPEmbeddingFunction()
client = chromadb.PersistentClient(config.multimodal_repository_path)
image_loader = ImageLoader()
collection = client.get_or_create_collection(
    name=config.multimodal_collection,
    embedding_function=ef,
    data_loader=image_loader,
    configuration = CreateCollectionConfiguration(
    hnsw=CreateHNSWConfiguration(
        space="cosine",
        ef_construction=200
    )
))

def load_image(filepath: str, tags: list[TagData] = [], web_url: str = ""):
    print(f"Saving image at {filepath}")

    cur_path = os.path.dirname(__file__)

    #new_path = os.path.relpath(filepath, cur_path)

    serialized_tags = [x.to_json_string() for x in tags]

    ids = [str(hash(filepath))] # Unique ID based on the file path
    # image_metadata = ImageMetaData(
    #     filepath=filepath,
    #     filename=os.path.basename(filepath),
    #     tags=json.dumps(serialized_tags),
    #     date_added=str(datetime.now(timezone.utc).timestamp()),
    #     web_url=web_url
    # ) 
    # metadatas = [image_metadata]

    print("\n-- Storing in ChromaDB --")
    collection.add(
        uris=[filepath], 
        metadatas=[{
            "filepath": filepath,
            "filename": os.path.basename(filepath),
            "tags": json.dumps(serialized_tags),
            "date_added": str(datetime.now(timezone.utc).timestamp()),
            "web_url": web_url
        }], 
        ids=ids
    )
    print(f"-- Success! Image embedding *{filepath}* has been stored in ChromaDB. --")
