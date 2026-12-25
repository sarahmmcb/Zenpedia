## Create Python virtual env

```
python -m venv .venv  # only need to do this once
```

Run `startup.ps1` to load env variables and activate the virtual env

## Install Dependencies

Install uv: https://docs.astral.sh/uv/getting-started/installation/

```
pipx install uv
```

Install the dependencies with `uv add`:

- fastapi[standard]
- chromadb
- huggingface_hub
- open_clip_torch
- ollama
- aiofiles

## Run the server

Run the server with

```
uv run fastapi dev
```

or

```
uvicorn server:app --reload
```

## View Swagger

Go to `localhost:8000/docs`
