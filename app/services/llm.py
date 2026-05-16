import requests

OLLAMA_URL = "http://localhost:11434/api/generate"

def generate_answer(query: str, context_chunks: list[str]) -> str:
    context = "\n\n".join(context_chunks)

    prompt = f"""
You are a helpful assistant.

Answer ONLY from the context.
If not found, say "I don't know".

Context:
{context}

Question:
{query}

Answer:
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": "tinyllama",
            "prompt": prompt,
            "stream": False
        }
    )

    try:
        data = response.json()
        print(f"LLM response data: {data}")
    except Exception:
        return f"Invalid response from LLM: {response.text}"

    # ✅ Safe handling
    if "response" in data:
        return data["response"]

    elif "error" in data:
        return f"LLM Error: {data['error']}"

    else:
        return f"Unexpected response: {data}"