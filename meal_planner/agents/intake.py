from google.adk.agents import LlmAgent
from ..config import lehmus_model

intake_agent = LlmAgent(
    name="intake_agent",
    model=lehmus_model(),
    description="Turns the user's request into a structured profile.",
    instruction="""Extract the user's meal-planning needs as JSON with keys:
pantry (list of strings), budget_eur (number), diet (list of strings),
servings (int), days (int, default 7).
Output ONLY the JSON.""",
    output_key="profile",
)