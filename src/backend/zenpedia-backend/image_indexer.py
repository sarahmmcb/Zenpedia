import glob, os, shutil

from dotenv import load_dotenv
from tags import tags
from configuration.application_config import Config
from models.indexing_models import AnalysisResult, TagData
from repository.image_loader import load_image

load_dotenv()

config = Config()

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
    print_available_tags()
    to_add = input("Please indicate which tags to add by their index in a comma-separated list, or enter (q) to go back to previous menu: ")
    if (to_add == 'q'):
        return

    to_add = to_add.split(',')
    try:
        to_add = [int(x) for x in to_add]
    except ValueError:
        print(f"Failed to parse entered value to int")
        return

    for index in to_add:        
        tag_data = TagData(tag=tags[index], index=index, confidence=1.0)
        result.tags.append(tag_data)
    
def print_available_tags():
    for key in tags.keys():
        print(f"{key}: {tags[key]}")


def print_assigned_tags(assigned_tags: list[TagData], filename: str):
    print(f"\nCurrently assigned tags for {filename}: \n")

    if (len(assigned_tags)==0):
        print("None")
    else:
        for tag in assigned_tags:
            print(f"tag: {tag.tag}, index: {tag.index}")


def main():
    for item in glob.iglob(f'{config.image_dir}/*'):
        if (item.endswith('.png') or item.endswith('.jpg')):
            print(f'\nProcessing image: {item}')
            filename = os.path.basename(item)

            result = AnalysisResult(tags=[])
            print_assigned_tags(result.tags, filename)
            skip_image = False

            while(True or len(result.tags) == 0):
                print("\n* You must add at least one tag *")
                choice = input("Would you like to add tags (A), remove tags (R), skip image (S), or submit (B)?: ").strip().lower()

                if choice == 'r':
                    result = remove_tags(result)
                    print_assigned_tags(result.tags, filename)
                elif choice == 'a':
                    add_tags(result)
                    print_assigned_tags(result.tags, filename)
                elif choice == 'b':
                    if (len(result.tags) > 0):
                        break
                elif choice == 's':
                    skip_image = True
                    break
                else:
                    print("Invalid input detected, please try again")

            if (not skip_image):
                web_url = input("\nEnter external web url for the image (optional): ")
                load_image(item, result.tags, web_url)
                dest = shutil.move(item, config.processed_image_dir)
                print(f"-- Image moved to {dest} directory --")
                skip_image = False
            


if __name__ == "__main__":
    main()