import os, requests
from dotenv import load_dotenv

load_dotenv()
r = requests.post(
    f"{os.environ['LEHMUS_BASE_URL']}/chat/completions",
    headers={"Authorization": f"Bearer {os.environ['LEHMUS_API_KEY']}"},
    json={"model": os.environ["MODEL_ID"],
          "messages": [{"role": "user", "content": "Say OK"}]},
    timeout=60,
)
print(r.status_code, r.text[:300])