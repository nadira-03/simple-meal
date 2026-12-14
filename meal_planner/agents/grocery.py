from google.adk.agents import LlmAgent
from ..config import lehmus_model

grocery_agent = LlmAgent(
    name="grocery_agent",
    model=lehmus_model(),
    description="Builds the grocery list from the approved plan.",
    instruction="""Profile:
{profile}

Approved plan:
{plan}

Write the final answer for the user: the meal plan per day (include meal
names and TheMealDB meal_id when present), then a grocery list of everything
needed that is NOT already in the pantry, merged and grouped by category.
Use the plan's ingredient list; do not invent extras.""",
    output_key="grocery_list",
)