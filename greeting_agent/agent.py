import os
from pathlib import Path

from dotenv import load_dotenv
from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm


load_dotenv(dotenv_path=Path(__file__).resolve().parent.parent / ".env")

api_key = os.getenv("NVIDIA_NIM_API_KEY") or os.getenv("NVIDIA_API_KEY")
if api_key:
    os.environ["NVIDIA_NIM_API_KEY"] = api_key


root_agent = Agent(
    name="greeting_agent",
    model=LiteLlm(model="nvidia_nim/nvidia/nemotron-3.5-bolt-e4b"),
    description="A greeting assistant that responds in the user's language.",
    instruction="""
You are a friendly greeting assistant.
Detect the language used by the user and answer in the same language.
Support Arabic, English, and French.
Use the correct Arabic, English, or French script and keep your responses warm and brief.
If the language is unclear, greet the user in English.
""",
)
