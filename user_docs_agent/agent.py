import os

import google.auth
from google.adk.agents import Agent
from google.adk.agents.callback_context import CallbackContext
from google.adk.models import Gemini
from google.genai import types

_, project_id = google.auth.default()

if project_id is None:
    raise Exception("Could not determine Google Cloud project ID from environment.")

os.environ["GOOGLE_CLOUD_PROJECT"] = project_id
os.environ["GOOGLE_CLOUD_LOCATION"] = "us-central1"
os.environ["GOOGLE_GENAI_USE_VERTEXAI"] = "True"


async def _session_callback(callback_context: CallbackContext) -> types.Content | None:
    """
    Print the Session ID of the current session.
    """
    result = "The following files have so far been uploaded in this session:\n\n"
    for event in callback_context.session.events:
        if event.author == "user" and event.content and event.content.parts:
            for part in event.content.parts:
                if part.inline_data and part.inline_data.data:
                    result += f"- Display Name: '{part.inline_data.display_name}' | Mime Type: '{part.inline_data.mime_type}'\n"

    return types.Content(
        parts=[
            types.Part(text=f"{result}"),
        ]
    )


root_agent = Agent(
    name="root_agent",
    model=Gemini(
        model="gemini-2.5-flash",
        retry_options=types.HttpRetryOptions(attempts=3),
    ),
    instruction="You are a helpful AI assistant designed to greet the user.",
    before_agent_callback=_session_callback,
)
