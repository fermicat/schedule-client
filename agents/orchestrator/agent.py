import os

from google.adk.agents import Agent
from google.adk.agents.remote_a2a_agent import RemoteA2aAgent, AGENT_CARD_WELL_KNOWN_PATH
from google.adk.models.lite_llm import LiteLlm

def pick_model():
    provider = os.getenv("LLM_PROVIDER", "gemini").lower()
    if provider == "openai":
        return LiteLlm(model=os.getenv("OPENAI_MODEL", "openai/gpt-4o"))
    return os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

# Remote specialists discovered via their Agent Card (well-known path)
flights = RemoteA2aAgent(
    name="flights_agent",
    description="Finds flight options and rough price ranges.",
    agent_card=f"http://127.0.0.1:8001{AGENT_CARD_WELL_KNOWN_PATH}",
)
hotels = RemoteA2aAgent(
    name="hotels_agent",
    description="Recommends lodging areas and hotel strategies.",
    agent_card=f"http://127.0.0.1:8002{AGENT_CARD_WELL_KNOWN_PATH}",
)
activities = RemoteA2aAgent(
    name="activities_agent",
    description="Builds a day-by-day activities itinerary.",
    agent_card=f"http://127.0.0.1:8003{AGENT_CARD_WELL_KNOWN_PATH}",
)
budget = RemoteA2aAgent(
    name="budget_agent",
    description="Checks budget totals and suggests tradeoffs.",
    agent_card=f"http://127.0.0.1:8004{AGENT_CARD_WELL_KNOWN_PATH}",
)

root_agent = Agent(
    name="hawaii_personal_agent",
    model=pick_model(),
    description="Personal travel planner that delegates to specialist A2A agents and merges results.",
    instruction=(
        "You are the Personal Agent coordinating a Hawaii trip plan.\n"
        "Process:\n"
        "1) Confirm missing constraints (month/dates, origin airport, travelers, island preference, budget).\n"
        "2) Delegate:\n"
        "   - flights_agent for flight options\n"
        "   - hotels_agent for lodging strategy\n"
        "   - activities_agent for a 5-day itinerary\n"
        "   - budget_agent to reconcile totals and propose adjustments\n"
        "3) Return a single cohesive plan with:\n"
        "   - Assumptions\n"
        "   - Flight options\n"
        "   - Lodging strategy\n"
        "   - 5-day itinerary\n"
        "   - Budget breakdown + alternatives if over budget\n"
        "Use your sub-agents whenever their specialty is needed."
    ),
    sub_agents=[flights, hotels, activities, budget],
)
