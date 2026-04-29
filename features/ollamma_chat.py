import requests

def ask_ollama(prompt):
    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "phi3",
                "prompt": prompt,
                "stream": False
            }
        )

        data = response.json()
        print("DEBUG:", data)   # 👈 ADD THIS

        return data.get("response", "No response from model")

    except Exception as e:
        return f"Ollama error: {e}"