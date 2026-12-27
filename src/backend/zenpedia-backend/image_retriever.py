"""
For running from command line
"""
import sys
from repository.image_query import get_images_semantic

def query_images(query: str):
    result = get_images_semantic(query)
    print(result)

if __name__ == "__main__":
    query_images(sys.argv[1])