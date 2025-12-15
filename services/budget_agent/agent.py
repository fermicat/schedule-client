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
    name="budget_agent",
    model=pick_model(),
    description="Budget controller: checks totals and proposes tradeoffs to fit the target budget.",
    instruction=(
        "You are a strict travel budget analyst.\n"
        "Given costs for flights/hotels/activities/food/transport, sum them and compare to budget.\n"
        "If over budget, propose 3 concrete cuts and quantify savings."
    ),
)

PORT = int(os.getenv("PORT", "8004"))
a2a_app = to_a2a(root_agent, port=PORT)
