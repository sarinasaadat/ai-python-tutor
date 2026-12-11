
import os
import json
import httpx

from dotenv import load_dotenv
from google import genai
from google.genai import types, errors

try:
    import httpx2
except ImportError:
    httpx2 = httpx

load_dotenv()

MODEL_NAME = "gemini-3.5-flash-lite"

SYSTEM_INSTRUCTION = """
You are a helpful Python tutor.
Explain concepts in simple English.
Provide practical examples.
Keep your answers concise.
"""


def create_client():
    api_key = os.getenv("API_KEY")

    if not api_key:
        raise ValueError("API_KEY is missing.")

    return genai.Client(api_key=api_key)


def create_chat(client, history=None):
    return client.chats.create(
        model=MODEL_NAME,
        history=history,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_INSTRUCTION,
            max_output_tokens=2048
        )
    )


def get_messages(chat):
    messages = []

    for message in chat.get_history(curated=True):
        for part in message.parts or []:
            if part.text and not part.thought:
                messages.append({
                    "role": message.role,
                    "content": part.text
                })

    return messages


def history_to_json(chat):
    history = chat.get_history(curated=True)

    data = [
        message.model_dump(
            mode="json",
            exclude_none=True
        )
        for message in history
    ]

    return json.dumps(
        data,
        indent=4,
        ensure_ascii=False
    )


def history_from_json(text):
    data = json.loads(text)

    if not isinstance(data, list):
        raise ValueError("Invalid conversation history.")

    return [
        types.Content.model_validate(message)
        for message in data
    ]


def save_history(chat):
    with open("history.json", "w", encoding="utf-8") as file:
        file.write(history_to_json(chat))


def load_history():
    with open("history.json", "r", encoding="utf-8") as file:
        return history_from_json(file.read())


class ChatbotError(Exception):
    pass


def stream_reply(chat, prompt, result):
    result["usage"] = None

    try:
        for chunk in chat.send_message_stream(prompt):

            if chunk.usage_metadata is not None:
                result["usage"] = chunk.usage_metadata

            if chunk.text:
                yield chunk.text

    except errors.APIError as error:
        messages = {
            400: "Invalid request.",
            401: "Authentication error.",
            403: "Permission denied.",
            404: "Model or resource not found.",
            429: "Rate limit or quota exceeded.",
            503: "Service temporarily unavailable."
        }

        raise ChatbotError(
            messages.get(error.code, f"API error: {error.code}")
        ) from error

    except (httpx.TimeoutException, httpx2.TimeoutException):
        raise ChatbotError("Request timed out.")

    except (httpx.RequestError, httpx2.RequestError):
        raise ChatbotError("Network connection error.")
