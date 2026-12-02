Folder and file responsibilities:

backend/app/ — Python application code.
config.py — Reads settings and secrets from environment variables.
main.py — Creates the FastAPI app and defines API routes.
prompts.py — Your editable system prompt and rules for both AI tasks.
llm_service.py — Communicates with the AI provider and validates its response.
schemas.py — Defines the API request and response formats.
.env — Your private API key and local settings. Do not commit this file.
.env.example — A safe template showing which settings are needed.
requirements.txt — Python packages the backend needs.
.gitignore — Prevents private/generated files from being committed.