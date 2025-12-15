import os
from google.adk.agents import Agent
from google.adk.a2a.utils.agent_to_a2a import to_a2a  # ADK A2A exposing helper
from google.adk.models.lite_llm import LiteLlm

def pick_model():
    provider = os.getenv("LLM_PROVIDER", "gemini").lower()
    if provider == "openai":
        return LiteLlm(model=os.getenv("OPENAI_MODEL", "openai/gpt-4o"))
    return os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

root_agent = Agent(
    name="flights_agent",
    model=pick_model(),
    description="Flight expert: proposes flight options & rough price ranges for Hawaii trips.",
    instruction=(
        "You are a flight specialist for Hawaii trips.\n"
        "Ask for missing constraints (origin city/airport, dates or month, flexibility, bags).\n"
        "Return 2-4 options with estimated price ranges and tradeoffs.\n"
        "Be explicit about assumptions when exact prices are unknown."
    ),
)

PORT = int(os.getenv("PORT", "8001"))
a2a_app = to_a2a(root_agent, port=PORT)
