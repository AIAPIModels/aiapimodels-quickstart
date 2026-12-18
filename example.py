import os
from openai import OpenAI

client = OpenAI(base_url="https://api.aiapimodels.com/v1", api_key=os.environ["AIAPIMODELS_API_KEY"])
response = client.chat.completions.create(model=os.getenv("AIAPIMODELS_MODEL", "gpt-6.2-sol"), messages=[{"role": "user", "content": "Hello! Reply in one sentence."}])
print(response.choices[0].message.content)
