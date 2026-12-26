import chromadb

def delete_image(image_name: str, db_path: str, collection: str):
    client = chromadb.PersistentClient("./" + db_path)
    collection = client.get_collection(name=collection)

    result = collection.get(
        ids=[image_name]
    )

    if (len(result['ids']) == 0):
        print(f"Image with name {image_name} was not found")
        return
    
    collection.delete(
        ids=[image_name]
    )

    print(f"Deleted image: {image_name}")

