import chromadb
import sys


def get_ids(db_path="chroma_image_db", collection="image_embeddings"):
    client = chromadb.PersistentClient("./" + db_path)
    collection = client.get_or_create_collection(name=collection)

    records = collection.get()
    print(records)
    # ids = records.ids
    # print(f"Ids: {ids}")


if __name__ == "__main__":
    get_ids(sys.argv[1], sys.argv[2])