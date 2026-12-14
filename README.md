# Simple-meal: meal-planning assistant

Multi-agent system (Google ADK + Lehmus AI) that turns your pantry, budget, and diet into a weekly meal plan and grocery list.

## Setup

1. Connect to the university VPN.
2. Clone the repo and set up Python:
   ```bash
   git clone https://github.com/nadira-03/simple-meal.git
   cd Simple-meal
   python -m venv .venv
   .venv\Scripts\activate        # Mac/Linux: source .venv/bin/activate
   pip install -r requirements.txt
   ```
3. Copy `.env.example` to `.env` and paste in the Lehmus API key (from Moodle). Never commit `.env`.

## Run

```bash
python scripts/smoke_test.py     # should print 200
adk run meal_planner
```

Try: `I have rice, eggs and onions. Budget 40 euros, vegetarian, 2 people.`

## Recipes

The planner calls [TheMealDB](https://www.themealdb.com/api.php) (free test key `1`) to search by ingredient/category and look up full recipes. Prices are still estimated by the model.

## Status

Agents run end to end with real recipe data from TheMealDB. Local web UI: run `streamlit run app.py`, then open http://localhost:8501

Next: real cost/pricing data.