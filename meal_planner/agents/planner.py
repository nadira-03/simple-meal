from google.adk.agents import LlmAgent
from ..config import lehmus_model
from ..tools.themealdb import (
    search_meals_by_ingredient,
    search_meals_by_category,
    get_meal_recipe,
)

planner_agent = LlmAgent(
    name="planner_agent",
    model=lehmus_model(),
    description="Creates the weekly meal plan from TheMealDB recipes.",
    instruction="""You plan dinners for this user profile:
{profile}

Feedback from the critic on your previous plan (empty on the first try):
{critique?}

Rules:
1. Use TheMealDB tools. Do NOT invent recipes.
2. Prefer pantry ingredients: call search_meals_by_ingredient for items in the pantry.
3. If diet includes vegetarian or vegan, also call search_meals_by_category
   with "Vegetarian" or "Vegan".
4. For each candidate you want to use, call get_meal_recipe with its id and
   use the returned ingredients in the plan.
5. One dinner per day for the number of days in the profile. Aim for variety
   (different meal ids). Skip meals that clearly break the diet.
6. If a search returns nothing, try another pantry item or category.

Output ONLY JSON:
{"days": [{"day": 1, "meal": "...", "meal_id": "...", "ingredients": ["name (measure)", "..."]}]}
""",
    tools=[search_meals_by_ingredient, search_meals_by_category, get_meal_recipe],
    output_key="plan",
)
