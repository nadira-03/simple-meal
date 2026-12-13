from google.adk.agents import LlmAgent
from ..config import lehmus_model

planner_agent = LlmAgent(
    name="planner_agent",
    model=lehmus_model(),
    description="Creates the weekly meal plan.",
    instruction="""You plan meals for this user profile:
{profile}

Feedback from the critic on your previous plan (empty on the first try):
{critique?}

Make a plan with one dinner per day for the number of days in the profile.
Use pantry items where possible and respect the diet.
Output JSON: {"days": [{"day": 1, "meal": "...", "ingredients": ["..."]}]}""",
    output_key="plan",
)