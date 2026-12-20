import chromadb
import os, sys
from pathlib import Path
from chromadb.utils.embedding_functions import OpenCLIPEmbeddingFunction
from chromadb.utils.data_loaders import ImageLoader
from huggingface_hub import login
from chromadb.api import CreateCollectionConfiguration
from chromadb.api.collection_configuration import CreateHNSWConfiguration

def load_images(db_path="chroma_image_db", collection="image_embeddings", image_path="test_images"):
    login(os.getenv('HF_TOKEN'))
    client = chromadb.PersistentClient("./" + db_path)
    ef = OpenCLIPEmbeddingFunction()
    image_loader = ImageLoader()
    collection = client.get_or_create_collection(
        name=collection,
        embedding_function=ef,
        data_loader=image_loader,
        configuration = CreateCollectionConfiguration(
        hnsw=CreateHNSWConfiguration(
            space="cosine",
            ef_construction=200
        )
    ))

    p = Path("./" + image_path)

    if not p.is_dir():
        print(f"Error: {image_path} is not a valid directory path")
        return

    for item in p.iterdir():

        ids = [str(hash(image_path))] # Unique ID based on the file path
        metadatas = [{
            "source": image_path, 
            "description": "Example object detected by CLIP",
            "original_filename": os.path.basename(image_path)
        }]

        print("\n--- Storing in ChromaDB ---")
        collection.add(
            uri=[image_path], 
            metadatas=metadatas, 
            ids=ids
        )
        print("Success! Image embedding has been stored in ChromaDB.")

def load_image(image_name: str, tags:list[str] = [], desc: str = '', db_path="chroma_image_db", collection="image_embeddings"):
    login(os.getenv('HF_TOKEN'))
    client = chromadb.PersistentClient("./" + db_path)
    ef = OpenCLIPEmbeddingFunction()
    image_loader = ImageLoader()
    collection = client.get_or_create_collection(name=collection, embedding_function=ef, data_loader=image_loader)

    ids = [str(hash(image_name))] # Unique ID based on the file path
    metadatas = [{
        "source": image_name, 
        "description": desc,
        "original_filename": os.path.basename(image_name),
        "tags": tags
    }]

    print("\n--- Storing in ChromaDB ---")
    collection.add(
        uris=[image_name], 
        metadatas=metadatas, 
        ids=ids
    )
    print("Success! Image embedding has been stored in ChromaDB.")

if __name__ == "__main__":
    tags = sys.argv[2].split(",")
    load_image(sys.argv[1], tags, sys.argv[3])