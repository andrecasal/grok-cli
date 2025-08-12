# Grok CLI

A command-line interface for chatting with Grok 3 or 4 models using the xAI API.

## Setup

1. Install Poetry: `pip install poetry` (if not already installed).
2. Clone this repo and navigate to the directory.
3. Install dependencies: `poetry install`.
4. Obtain an API key from https://x.ai/api and set it as an environment variable:
   -  Export `XAI_API_KEY=your_api_key_here` (or add to a `.env` file in the project root).

## Usage

Run `poetry run grok-cli chat` (or install globally with `poetry build` and `pip install dist/*.whl` for direct `grok-cli chat`).

In the chat:

-  Type messages to chat with Grok.
-  `/model grok-3` or `/model grok-4`: Switch models.
-  `/help`: Show commands.
-  `/clear`: Clear conversation history.
-  `/exit`: Quit.

Note: This tool assumes access to the xAI API. For API details, visit https://x.ai/api.
