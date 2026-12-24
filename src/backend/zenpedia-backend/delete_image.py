import chromadb
import sys
from dotenv import load_dotenv
from configuration.application_config import Config

load_dotenv()
config = Config()

def delete_image(image_name: str, db_path=config.multimodal_repository_path, collection=config.multimodal_collection):
    client = chromadb.PersistentClient("./" + db_path)
    collection = client.get_collection(name=collection)
    collection.delete(
        where={"original_filename": image_name}
    )

if __name__ == "__main__":
    delete_image(sys.argv[1])
