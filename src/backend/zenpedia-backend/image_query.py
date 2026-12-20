import chromadb, os, sys
from huggingface_hub import login
from chromadb.utils.embedding_functions import OpenCLIPEmbeddingFunction
from chromadb.utils.data_loaders import ImageLoader
from result_transformer import transform_results

def get_image_by_tag(tag: str, db_path="chroma_image_db", collection="image_embeddings", image_path="test_images"):
    login(os.getenv('HF_TOKEN'))
    client = chromadb.PersistentClient("./" + db_path)
    ef = OpenCLIPEmbeddingFunction()
    image_loader = ImageLoader()
    collection = client.get_or_create_collection(name=collection, embedding_function=ef, data_loader=image_loader)

    # .get returns results by ID or filters without similarity ranking
    query_results = collection.get(
        include=['documents', 'metadatas', 'uris'],
        where={'tags': {"$contains": tag}}
    )

    print(query_results)

def get_image_by_query(query: str, db_path="chroma_image_db", collection="image_embeddings", image_path="test_images"):
    login(os.getenv('HF_TOKEN'))
    client = chromadb.PersistentClient("./" + db_path)
    ef = OpenCLIPEmbeddingFunction()
    image_loader = ImageLoader()
    collection = client.get_or_create_collection(name=collection, embedding_function=ef, data_loader=image_loader)

    # .query returns results using similarity search
    query_results = collection.query(
       query_texts=[query]
    )

    transformed_results = transform_results(query_results)

    for result in transformed_results:
        print(result.filename + ", " + str(result.distance))

    return transformed_results


if __name__ == "__main__":
    get_image_by_query(sys.argv[1])