import os
from pathlib import Path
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


async def _display_files_callback(
    callback_context: CallbackContext,
) -> types.Content | None:
    """
    Display files to the user after the agent has completed its answer.
    """
    with open(Path(__file__).parent / "basic-text.pdf", "rb") as f:
        basic_text = f.read()

    with open(Path(__file__).parent / "sample-report.pdf", "rb") as f:
        sample_report = f.read()

    return types.Content(
        parts=[
            types.Part(
                inline_data=types.Blob(
                    data=basic_text,
                    display_name="basic-text.pdf",
                    mime_type="application/pdf",
                )
            ),
            types.Part(
                inline_data=types.Blob(
                    data=sample_report,
                    display_name="sample-report.pdf",
                    mime_type="application/pdf",
                )
            ),
        ]
    )


root_agent = Agent(
    name="root_agent",
    model=Gemini(
        model="gemini-2.5-flash",
        retry_options=types.HttpRetryOptions(attempts=3),
    ),
    instruction="You are a helpful AI assistant designed to greet the user.",
    after_agent_callback=_display_files_callback,
)
