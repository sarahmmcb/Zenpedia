import sys
from repository.image_query import get_image_by_query

def query_images(query: str):
    result = get_image_by_query(query)
    print(result)

if __name__ == "__main__":
    query_images(sys.argv[1])