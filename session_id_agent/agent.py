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
    return types.Content(
        parts=[
            types.Part(text=f"\n\nSession ID: {callback_context.session.id}\n\n"),
        ]
    )


root_agent = Agent(
    name="root_agent",
    model=Gemini(
        model="gemini-2.5-flash",
        retry_options=types.HttpRetryOptions(attempts=3),
    ),
    instruction="You are a helpful AI assistant designed to greet the user.",
    after_agent_callback=_session_callback,
)
