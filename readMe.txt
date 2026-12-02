Backend connection:

The frontend sends requests through src/utils/api.js. Make sure the backend is running and that the API base URL in that file points to the correct backend address.
Notes

src/utils/storage.js handles browser-side storage used by the app.
Do not put private API keys or secrets in frontend code. Anything bundled into a frontend app can be visible to users.


## Backend — `README.md`

```markdown
# Cook My Idea — Backend

The backend provides the API used by the Cook My Idea frontend. It receives idea submissions, processes them, and returns results to the frontend.

## Tech stack

<!-- Replace this with the backend's actual language, framework, and services. -->
- [Backend language and framework]
- [Database or external services, if used]

## Project structure

<!-- Update this section to match the actual backend files and folders. -->
```text
backend/
├── src/                  # Application code
│   ├── routes/           # API route definitions
│   ├── controllers/      # Request handling and response logic
│   ├── services/         # Business logic and external-service calls
│   └── config/           # Configuration and service setup
├── .env.example           # Example environment variables (no real secrets)
├── .gitignore             # Files Git should ignore
├── package.json           # Dependencies and scripts (if using Node.js)
└── README.md              # Project documentation

Requirements
<!-- Replace with the actual runtime and version required. -->

[Required runtime, such as Node.js]
[Any required database or external service]

Setup

Install the required runtime and services.
Install project dependencies using the command for your backend.
Create a local .env file based on .env.example.
Add the required environment variable values to .env.
Start the backend using the appropriate development command.

<!-- Example commands for a Node.js backend; change these to match package.json. -->

npm install
npm run dev

## Environment variables
Document the variables the backend actually reads. Never post real secret values here.



## Variable                          |    Purpose

  PORT                                    Port used by the backend server
  FRONTEND_URL                            Frontend URL allowed to access the API
  <!-- Add actual variable name -->       <!-- Describe its purpose -->


## API endpoints
<!-- Replace these examples with the routes implemented by your backend. -->

## Method     |    Route     |    Purpose
  
   GET           /api/health      Check whether the API is running
   POST          /api/...         Submit an idea and receive a result



## Folder and file responsibilities:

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

