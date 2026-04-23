import requests

def ask_ollama(prompt):
    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3",   # you can change model here
                "prompt": prompt,
                "stream": False
            }
        )

        data = response.json()
        return data.get("response", "Sorry, I couldn't understand.")

    except Exception as e:
        return f"Ollama error: {str(e)}"