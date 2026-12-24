import glob, sys
import ollama
import asyncio

from dotenv import load_dotenv
from tags import tags
from configuration.application_config import Config
from ai.prompt_provider import PromptProvider
from models.indexing_models import AnalysisResult, TagData

load_dotenv()

config = Config()

def map_response(response: str) -> AnalysisResult:
    """
    Extract the LLM response, validate and parse into JSON
    """
    content = response.message.content
    return AnalysisResult.model_validate_json(content)

def remove_tags(result: AnalysisResult) -> AnalysisResult:
    """
    Prompts user to provide a comma-delimited list of tag indexes to remove
    """
    to_remove = input("Please indicate which tags to remove by their index in a comma-separated list: ").split(',')
    print(f"to remove: {to_remove}")

    to_remove = [int(x) for x in to_remove]
        
    new_tags = [x for x in result.tags if x.index not in to_remove]
    print(f"new_tags: {new_tags}")
    result.tags = new_tags
    return result

def add_tags(result: AnalysisResult) -> AnalysisResult:
    print_tags()
    to_add = input("Please indicate which tags to add by their index in a comma-separated list: ").split(',')
    to_add = [int(x) for x in to_add]

    for index in to_add:        
        tag_data = TagData(tag=tags[index], index=index, confidence=1.0)
        result.tags.append(tag_data)

    print(f"tags after adding: {result.tags}")
    

def print_tags():
    for key in tags.keys():
        print(f"{key}: {tags[key]}")

async def main():

    prompt_provider = PromptProvider('ai/prompts')
    prompt = await prompt_provider.get_prompt_async('tag_image_prompt')

    for item in glob.iglob(f'{config.image_dir}/*'):
        if (item.endswith('.png')):
            print(f'Processing image: {item}')
            response = ollama.chat(
                model=config.llm_model,
                messages=[{
                    'role': 'user',
                    'content': prompt,
                    'images': [item]
                }],
                format=AnalysisResult.model_json_schema(),
                options={'temperature': 0}
            )

            result = map_response(response)

            print(result)

            while(True):
                choice = input("Would you like to remove tags (R), add tags (A) or pass (P)?: ").strip().lower()

                if choice == 'r':
                    result = remove_tags(result)
                    print(f"After tag removal: {result}")
                elif choice == 'a':
                    add_tags(result)
                elif choice == 'p':
                    break
                else:
                    print("Invalid input detected, please try again")

            # TODO: Save to ChromaDB


asyncio.run(main())