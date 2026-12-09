import time
from google import genai
from google.genai import types

client = genai.Client()
prompt = "Customer says: 'My March invoice charged $499 twice after I downgraded on March 2.'"
start = time.time()
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt,
    config=types.GenerateContentConfig(
        system_instruction="You are an enterprise billing triage classifier. Return concise JSON.",
        temperature=0,
    ),
)
print(f"Latency: {round((time.time() - start) * 1000)}ms | Output: {response.text}")
print("Usage:", response.usage_metadata)
