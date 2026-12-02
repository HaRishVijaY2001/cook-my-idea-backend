"""Call Groq's OpenAI-compatible API and parse its JSON responses."""

import json
from importlib import import_module
from typing import Any

from app.config import settings
from app.prompts import IMPROVE_SYSTEM_PROMPT, REVIEW_SYSTEM_PROMPT

AsyncOpenAI = import_module("openai").AsyncOpenAI


# Connect to Groq without exposing the API key to the frontend.
client = AsyncOpenAI(
    api_key=settings.groq_api_key,
    base_url="https://api.groq.com/openai/v1",
)


def _parse_json_response(response_text: str) -> dict[str, Any]:
    """Parse a model response as JSON and raise an error if it is invalid."""

    try:
        result = json.loads(response_text)
    except json.JSONDecodeError as error:
        raise ValueError("The AI returned invalid JSON. Please try again.") from error

    if not isinstance(result, dict):
        raise ValueError("The AI returned an unexpected response format.")

    return result


async def _request_json(
    system_prompt: str,
    user_data: dict[str, Any],
) -> dict[str, Any]:
    """Send a request to Groq and return the response as a JSON object."""

    response = await client.chat.completions.create(
        model=settings.groq_model,
        messages=[
            {"role": "system", "content": system_prompt},
            {
                "role": "user",
                "content": json.dumps(user_data, ensure_ascii=False),
            },
        ],
        response_format={"type": "json_object"},
    )

    content = response.choices[0].message.content

    if not content:
        raise ValueError("The AI returned an empty response. Please try again.")

    return _parse_json_response(content)


async def create_idea_review(idea: str, answers: list[str]) -> dict[str, Any]:
    """Review an idea or ask focused follow-up questions if needed."""

    user_data = {
        "idea": idea.strip(),
        "follow_up_answers": [answer.strip() for answer in answers if answer.strip()],
    }

    return await _request_json(REVIEW_SYSTEM_PROMPT, user_data)


async def create_improved_idea(
    idea: str,
    review: dict[str, Any],
) -> dict[str, Any]:
    """Rewrite the idea clearly while preserving its original intent."""

    user_data = {
        "idea": idea.strip(),
        "review": review,
    }

    return await _request_json(IMPROVE_SYSTEM_PROMPT, user_data)