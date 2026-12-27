from pydantic_settings import BaseSettings

class Config(BaseSettings):
    """
      Application settings as loaded from env file
    """

    hf_token: str
    llm_model: str
    environment: str
    image_dir: str
    processed_image_dir: str
    multimodal_repository_path: str
    multimodal_collection: str

    def __init__(self, env_file: str = '.env') -> None:
        super().__init__(env_file)