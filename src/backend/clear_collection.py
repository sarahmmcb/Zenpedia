import chromadb

def clear_collection(db_path="chroma_image_db", collection="image_embeddings",):
    client = chromadb.PersistentClient("./" + db_path)
    collection = client.get_collection(name=collection)
    collection.delete(
        ids = ['-861664743699620525', '4650507109827663096', '3761316439006725481', '1596603494834584871']
    )

if __name__ == "__main__":
    clear_collection()
