class ImageResult:
    """
    Properties of an image returned by ChromaDB. Distance is how far away this image's
    embedding is from the query vector. Smaller distance = higher rank.
    """
    def __init__(self, id, embedding, description, tags, filepath, filename, distance):
        self.id = id
        self.embedding = embedding
        self.description = description
        self.tags= tags
        self.filepath = filepath
        self.filename = filename
        self.distance = distance
