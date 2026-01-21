import requests

# Chat messages
messages = [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "What's the capital of France?"}
]

# Convert chat messages into a plain text prompt
prompt = ""
for msg in messages:
    role = msg["role"]
    content = msg["content"]
    if role == "system":
        prompt += f"[system] {content}\n"
    elif role == "user":
        prompt += f"[user] {content}\n"
    elif role == "assistant":
        prompt += f"[assistant] {content}\n"

print("prompt: ", prompt)

# Send the prompt to Ollama's `/api/generate` endpoint
response = requests.post(
    "http://localhost:11434/api/generate",
    json={
        "model": "deepseek-r1:8b",       # pulled via `ollama pull llama3`
        "prompt": prompt.strip(),
        "stream": False
    }
)

# Extract the response text
data = response.json()
print("Assistant:", data["response"])

messages.append({"role":"assistant", "content":data["response"]})
