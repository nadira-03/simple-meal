import os
from dotenv import load_dotenv
from google.adk.models.lite_llm import LiteLlm

load_dotenv()

def lehmus_model(model_id: str | None = None) -> LiteLlm:
    return LiteLlm(
        model=f"openai/{model_id or os.environ['MODEL_ID']}",
        api_base=os.environ["LEHMUS_BASE_URL"],
        api_key=os.environ["LEHMUS_API_KEY"],
    )