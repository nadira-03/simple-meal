from google.adk.agents import LlmAgent
from google.adk.tools import ToolContext
from ..config import lehmus_model

def exit_loop(tool_context: ToolContext) -> dict:
    """Call this ONLY when the meal plan is approved."""
    tool_context.actions.escalate = True
    return {"status": "approved"}

critic_agent = LlmAgent(
    name="critic_agent",
    model=lehmus_model(),
    description="Reviews the plan for budget, diet and variety.",
    instruction="""Profile:
{profile}

Plan:
{plan}

Check: does it respect the diet, look realistic for the budget, avoid
repeating the same meal, and use real TheMealDB recipes (each day should
have a meal_id)? If it is acceptable, call the exit_loop tool.
Otherwise, list the specific changes the planner must make.""",
    tools=[exit_loop],
    output_key="critique",
)