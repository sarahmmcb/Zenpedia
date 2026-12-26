import sys
from dotenv import load_dotenv
from repository.delete_image import delete_image
from configuration.application_config import Config

load_dotenv()
config = Config()

def image_delete(image_name: str):
    delete_image(image_name, config.multimodal_repository_path, config.multimodal_collection)

if __name__ == "__main__":
    image_delete(sys.argv[1])