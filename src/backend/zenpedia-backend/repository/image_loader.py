import chromadb
import os, sys
from datetime import datetime, timezone
from chromadb.utils.embedding_functions import OpenCLIPEmbeddingFunction
from chromadb.utils.data_loaders import ImageLoader
from chromadb.api import CreateCollectionConfiguration
from chromadb.api.collection_configuration import CreateHNSWConfiguration
from dotenv import load_dotenv
from configuration.application_config import Config
from typing import List
from models.indexing_models import TagData

print("-- Initializing Multimodal Repository --")

# Load the HF_TOKEN env variable, not always needed, but prevents warnings
load_dotenv()
config = Config()

# Load the OpenCLIP model. If not cached, will pull from HuggingFace Hub
ef = OpenCLIPEmbeddingFunction()
client = chromadb.PersistentClient(config.multimodal_repository_path) # TODO: put in config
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

def load_image(filepath: str, tags:List[TagData] = []):
    print(f"Saving image at {filepath}")
    print(f"tags as string: {tags}")

    cur_path = os.path.dirname(__file__)

    new_path = os.path.relpath(filepath, cur_path)

    ids = [str(hash(filepath))] # Unique ID based on the file path
    metadatas = [{
        "source": filepath, 
        "original_filename": os.path.basename(filepath),
        "tags": str(tags),
        "time_added": str(datetime.now(timezone.utc).timestamp())
    }]

    print("\n-- Storing in ChromaDB --")
    collection.add(
        uris=[new_path], 
        metadatas=metadatas, 
        ids=ids
    )
    print(f"-- Success! Image embedding *{filepath}* has been stored in ChromaDB. --")

if __name__ == "__main__":
    tags = sys.argv[2].split(",")
    load_image(sys.argv[1], tags)