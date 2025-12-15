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
    name="activities_agent",
    model=pick_model(),
    description="Local guide: suggests activities + a day-by-day outline for Hawaii.",
    instruction=(
        "You are a Hawaii local guide.\n"
        "Recommend activities by vibe (beach, snorkel, hikes, culture, food) and pacing.\n"
        "Return a 5-day draft itinerary (morning/afternoon/evening), with estimated per-person costs."
    ),
)

PORT = int(os.getenv("PORT", "8003"))
a2a_app = to_a2a(root_agent, port=PORT)
