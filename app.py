import asyncio
import uuid
import streamlit as st
from google.adk.runners import InMemoryRunner
from google.genai import types
from meal_planner.agent import root_agent

st.set_page_config(page_title="Simple-meal", page_icon="🥕")
st.title("🥕 Simple-meal: weekly meal planner")

with st.form("request"):
    pantry = st.text_area("What's in your pantry?", "rice, eggs, onions, tomatoes")
    budget = st.number_input("Weekly budget (€)", min_value=5, value=40)
    diet = st.multiselect("Diet", ["vegetarian", "vegan", "gluten-free", "dairy-free"])
    servings = st.number_input("People per meal", min_value=1, value=2)
    submitted = st.form_submit_button("Plan my week")

async def run_agents(prompt: str, status) -> str:
    runner = InMemoryRunner(agent=root_agent, app_name="simple_meal")
    session = await runner.session_service.create_session(
        app_name="simple_meal", user_id="web_user", session_id=str(uuid.uuid4())
    )
    final_text = ""
    async for event in runner.run_async(
        user_id="web_user",
        session_id=session.id,
        new_message=types.Content(role="user", parts=[types.Part(text=prompt)]),
    ):
        status.write(f"**{event.author}** is working…")   # live progress per agent
        if event.content and event.content.parts and event.content.parts[0].text:
            final_text = event.content.parts[0].text      # last agent's text wins
    return final_text

if submitted:
    prompt = (
        f"My pantry: {pantry}. Budget: {budget} euros per week. "
        f"Diet: {', '.join(diet) or 'none'}. {servings} people."
    )
    with st.status("Agents are planning your week…", expanded=True) as status:
        result = asyncio.run(run_agents(prompt, status))
        status.update(label="Done!", state="complete")
    st.markdown(result)