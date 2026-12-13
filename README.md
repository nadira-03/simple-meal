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
python scripts/smoke-test.py     # should print 200
adk run meal_planner
```

Try: `I have rice, eggs and onions. Budget 40 euros, vegetarian, 2 people.`

## Status

The agents work end to end, but the recipes and prices are still made up by the model.

Next: Implement API for real recipes and costs? Build a simple app/web page.