import aiofiles

class PromptProvider:
    """
    Class with logic to load a prompt (i.e. MD file) from a given directory 
    and store it in a cache so it doesn't have to read from file each time
    within a single process
    """
    def __init__(self, prompts_dir: str = 'prompts') -> None:
        self.prompts_dir = prompts_dir
        self.prompts = {} # prompt cache

    async def get_prompt_async(self, name: str) -> str:
        prompt = self.prompts.get(name, None)

        if prompt:
            return prompt

        try:
            async with aiofiles.open(self.prompts_dir + '/' + name + '.md', 'r') as text_in:
                prompt = await text_in.read()
                self.prompts[name] = prompt # cache the prompt
                return prompt
        except FileNotFoundError:
            print(f"Could not find requested prompt: {name}")
            raise FileNotFoundError(
                f"No prompt found for name {name} in directory {self.prompts_dir}"
            )
