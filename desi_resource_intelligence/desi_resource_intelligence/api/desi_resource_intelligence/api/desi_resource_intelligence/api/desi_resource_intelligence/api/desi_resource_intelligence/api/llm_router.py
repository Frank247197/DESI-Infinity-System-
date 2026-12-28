import os
import requests

class LLMRouter:
    """Routes LLM requests with automatic failover across free providers."""

    def __init__(self):
        self.providers = [
            ("gemini", os.getenv("GEMINI_API_KEY", "")),
            ("groq", os.getenv("GROQ_API_KEY", "")),
            ("openrouter", os.getenv("OPENROUTER_API_KEY", "")),
            ("cohere", os.getenv("COHERE_API_KEY", "")),
            ("mistral", os.getenv("MISTRAL_API_KEY", "")),
        ]

    def available(self):
        return [(name, key) for name, key in self.providers if key]

    def generate(self, prompt: str, system: str = "") -> dict:
        for name, key in self.available():
            try:
                if name == "gemini":
                    return self._gemini(prompt, system, key)
                if name == "groq":
                    return self._groq(prompt, system, key)
                if name == "openrouter":
                    return self._openrouter(prompt, system, key)
            except Exception:
                continue
        return {"error": "No LLM provider available or all failed."}

    def _gemini(self, prompt, system, key):
        url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={key}"
        payload = {"contents": [{"parts": [{"text": system + "\n" + prompt}]}]}
        res = requests.post(url, json=payload, timeout=30)
        res.raise_for_status()
        return {"provider": "gemini", "text": res.json()["candidates"][0]["content"]["parts"][0]["text"]}

    def _groq(self, prompt, system, key):
        url = "https://api.groq.com/openai/v1/chat/completions"
        headers = {"Authorization": f"Bearer {key}"}
        payload = {"model": "llama3-8b-8192", "messages": [{"role": "system", "content": system}, {"role": "user", "content": prompt}]}
        res = requests.post(url, headers=headers, json=payload, timeout=30)
        res.raise_for_status()
        return {"provider": "groq", "text": res.json()["choices"][0]["message"]["content"]}

    def _openrouter(self, prompt, system, key):
        url = "https://openrouter.ai/api/v1/chat/completions"
        headers = {"Authorization": f"Bearer {key}"}
        payload = {"model": "meta-llama/llama-3-8b-instruct:free", "messages": [{"role": "system", "content": system}, {"role": "user", "content": prompt}]}
        res = requests.post(url, headers=headers, json=payload, timeout=30)
        res.raise_for_status()
        return {"provider": "openrouter", "text": res.json()["choices"][0]["message"]["content"]}
