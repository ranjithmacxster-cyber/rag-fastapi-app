import requests

OLLAMA_URL = "http://localhost:11434/api/generate"

def generate_answer(query: str, context_chunks: list[str]) -> str:
    # Better structured context
    context = "\n\n".join(
        [f"Chunk {i+1}:\n{chunk}" for i, chunk in enumerate(context_chunks)]
    )

    # 🔥 Improved RAG prompt
    prompt = f"""
You are a highly accurate AI assistant that answers questions based ONLY on the given context.

RULES:
- Use ONLY the information from the context
- DO NOT make up information
- If the answer is not clearly found, respond exactly with: I don't know
- Combine information from multiple chunks if needed
- Keep answer clear, factual, and 2–4 sentences

CONTEXT:
{context}

QUESTION:
{query}

FINAL ANSWER:
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": "llama3.2",  # 🔥 upgraded model
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0.2,   # more factual answers
                "top_p": 0.9
            }
        }
    )

    try:
        data = response.json()
        print(f"LLM response data: {data}")
    except Exception:
        return f"Invalid response from LLM: {response.text}"

    # ✅ Safe handling
    if "response" in data:
        return data["response"].strip()

    elif "error" in data:
        return f"LLM Error: {data['error']}"

    else:
        return f"Unexpected response: {data}"