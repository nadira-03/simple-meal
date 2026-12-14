"""TheMealDB recipe tools for the planner agent.

Free educational API key is ``1``. No paid key required for this course project.
Docs: https://www.themealdb.com/api.php
"""

from __future__ import annotations

import requests

BASE_URL = "https://www.themealdb.com/api/json/v1/1"
TIMEOUT_S = 20

def _get(path: str, params: dict | None = None) -> dict:
    try:
        r = requests.get(f"{BASE_URL}/{path}", params=params or {}, timeout=TIMEOUT_S)
        r.raise_for_status()
        return r.json()
    except requests.RequestException as e:
        return {"meals": None, "error": f"TheMealDB request failed: {e}"}

def _summarize_meal(meal: dict) -> dict:
    return {
        "id": meal.get("idMeal"),
        "name": meal.get("strMeal"),
        "thumb": meal.get("strMealThumb"),
    }

def _ingredients_from_meal(meal: dict) -> list[dict]:
    items: list[dict] = []
    for i in range(1, 21):
        name = (meal.get(f"strIngredient{i}") or "").strip()
        measure = (meal.get(f"strMeasure{i}") or "").strip()
        if not name:
            continue
        items.append({"ingredient": name, "measure": measure})
    return items

def search_meals_by_ingredient(ingredient: str) -> dict:
    """Find meals that use a single main ingredient (e.g. rice, chicken, onion).

    Returns up to 12 meal summaries with id and name. Call get_meal_recipe
    for full ingredients. Spaces in the ingredient become underscores.
    """
    query = ingredient.strip().replace(" ", "_")
    if not query:
        return {"meals": [], "error": "ingredient is required"}

    data = _get("filter.php", {"i": query})
    meals = data.get("meals") or []
    return {"meals": [_summarize_meal(m) for m in meals[:12]]}

def search_meals_by_category(category: str) -> dict:
    """Find meals in a TheMealDB category.

    Useful diet categories include Vegetarian, Vegan, Seafood, Chicken, Pasta,
    Breakfast, Side, Starter, Dessert, Beef, Lamb, Pork, Goat, Miscellaneous.
    """
    query = category.strip()
    if not query:
        return {"meals": [], "error": "category is required"}

    data = _get("filter.php", {"c": query})
    meals = data.get("meals") or []
    return {"meals": [_summarize_meal(m) for m in meals[:12]]}

def get_meal_recipe(meal_id: str) -> dict:
    """Fetch the full recipe for a meal id from search/filter results.

    Returns name, category, area, ingredients with measures, and a short
    instructions preview. Use this before putting a meal into the plan.
    """
    meal_id = (meal_id or "").strip()
    if not meal_id:
        return {"error": "meal_id is required"}

    data = _get("lookup.php", {"i": meal_id})
    meals = data.get("meals") or []
    if not meals:
        return {"error": f"no meal found for id {meal_id}"}

    meal = meals[0]
    instructions = (meal.get("strInstructions") or "").strip()
    preview = instructions[:400] + ("…" if len(instructions) > 400 else "")
    return {
        "id": meal.get("idMeal"),
        "name": meal.get("strMeal"),
        "category": meal.get("strCategory"),
        "area": meal.get("strArea"),
        "ingredients": _ingredients_from_meal(meal),
        "instructions_preview": preview,
        "source": meal.get("strSource") or meal.get("strYoutube"),
    }
