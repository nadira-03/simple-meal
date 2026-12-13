from google.adk.agents import SequentialAgent, LoopAgent
from .agents.intake import intake_agent
from .agents.planner import planner_agent
from .agents.critic import critic_agent
from .agents.grocery import grocery_agent

plan_review_loop = LoopAgent(
    name="plan_review_loop",
    sub_agents=[planner_agent, critic_agent],
    max_iterations=3,
)

root_agent = SequentialAgent(
    name="meal_planner",
    sub_agents=[intake_agent, plan_review_loop, grocery_agent],
)