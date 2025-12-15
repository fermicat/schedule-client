import os
from google.adk.agents import Agent
from google.adk.a2a.utils.agent_to_a2a import to_a2a
from google.adk.models.lite_llm import LiteLlm

def pick_model():
    provider = os.getenv("LLM_PROVIDER", "gemini").lower()
    if provider == "openai":
        return LiteLlm(model=os.getenv("OPENAI_MODEL", "openai/gpt-4o"))
    return os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

root_agent = Agent(
    name="hotels_agent",
    model=pick_model(),
    description="Hotel expert: recommends areas + hotel types for Hawaii based on budget and preferences.",
    instruction=(
        "You are a Hawaii lodging specialist.\n"
        "Clarify island preference (Oahu/Maui/Big Island/Kauai), budget per night, and style.\n"
        "Return 3 lodging strategies (budget/mid/premium) with pros/cons and rough nightly costs."
    ),
)

PORT = int(os.getenv("PORT", "8002"))
a2a_app = to_a2a(root_agent, port=PORT)
