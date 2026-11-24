"""
Dual LLM Provider Adapter
Supports Ollama local (qwen2.5-coder:7b) and Google Gemini API Key,
with a deterministic RulesOnlyAdapter fallback.
"""
import os
import json
import logging
from abc import ABC, abstractmethod
from typing import Optional, Dict, Any
import httpx

logger = logging.getLogger("consent_engine.llm")

class BaseLLMAdapter(ABC):
    @abstractmethod
    def generate_json(self, prompt: str, schema: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Generates structured JSON output."""
        pass

    @abstractmethod
    def generate_text(self, prompt: str) -> str:
        """Generates plain text output."""
        pass

class OllamaAdapter(BaseLLMAdapter):
    def __init__(
        self,
        base_url: Optional[str] = None,
        model: Optional[str] = None,
        timeout: float = 60.0
    ):
        self.base_url = (base_url or os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")).rstrip("/")
        self.model = model or os.getenv("OLLAMA_MODEL", "qwen2.5-coder:7b")
        self.timeout = timeout

    def generate_json(self, prompt: str, schema: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        url = f"{self.base_url}/api/generate"
        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False,
            "format": "json",
            "options": {
                "temperature": 0.0,
                "seed": 42,
                "num_ctx": 8192,
            }
        }
        try:
            with httpx.Client(timeout=self.timeout) as client:
                res = client.post(url, json=payload)
                res.raise_for_status()
                data = res.json()
                response_text = data.get("response", "{}")
                return json.loads(response_text)
        except Exception as e:
            logger.warning("Ollama generate_json failed (%s), returning fallback.", e)
            return {"error": str(e), "raw_response": None}

    def generate_text(self, prompt: str) -> str:
        url = f"{self.base_url}/api/generate"
        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0.0,
                "seed": 42,
                "num_ctx": 8192,
            }
        }
        try:
            with httpx.Client(timeout=self.timeout) as client:
                res = client.post(url, json=payload)
                res.raise_for_status()
                return res.json().get("response", "")
        except Exception as e:
            logger.warning("Ollama generate_text failed: %s", e)
            return f"[Error connecting to Ollama: {e}]"

class GeminiAdapter(BaseLLMAdapter):
    def __init__(
        self,
        api_key: Optional[str] = None,
        model: Optional[str] = None,
        timeout: float = 45.0
    ):
        self.api_key = api_key or os.getenv("GEMINI_API_KEY", "")
        self.model = model or os.getenv("GEMINI_MODEL", "3.5flash")
        self.timeout = timeout

    def generate_json(self, prompt: str, schema: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY is not configured.")

        url = f"https://generativelanguage.googleapis.com/v1beta/models/{self.model}:generateContent?key={self.api_key}"
        gen_config = {
            "responseMimeType": "application/json",
            "temperature": 0.0,
        }
        if schema:
            gen_config["responseSchema"] = schema

        payload = {
            "contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": gen_config,
        }
        try:
            with httpx.Client(timeout=self.timeout) as client:
                res = client.post(url, json=payload)
                res.raise_for_status()
                data = res.json()
                candidates = data.get("candidates", [])
                if candidates:
                    parts = candidates[0].get("content", {}).get("parts", [])
                    if parts:
                        text = parts[0].get("text", "{}")
                        return json.loads(text)
                return {}
        except Exception as e:
            logger.warning("Gemini generate_json failed: %s", e)
            return {"error": str(e)}

    def generate_text(self, prompt: str) -> str:
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY is not configured.")

        url = f"https://generativelanguage.googleapis.com/v1beta/models/{self.model}:generateContent?key={self.api_key}"
        payload = {
            "contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {"temperature": 0.0},
        }
        try:
            with httpx.Client(timeout=self.timeout) as client:
                res = client.post(url, json=payload)
                res.raise_for_status()
                data = res.json()
                candidates = data.get("candidates", [])
                if candidates:
                    parts = candidates[0].get("content", {}).get("parts", [])
                    if parts:
                        return parts[0].get("text", "")
                return ""
        except Exception as e:
            logger.warning("Gemini generate_text failed: %s", e)
            return f"[Error connecting to Gemini: {e}]"

class RulesOnlyAdapter(BaseLLMAdapter):
    """Deterministic rule-based fallback when no LLM is operational."""
    def generate_json(self, prompt: str, schema: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        return {
            "status": "deterministic_fallback",
            "message": "Operación procesada mediante motor determinista de reglas (0 tokens LLM).",
            "findings": []
        }

    def generate_text(self, prompt: str) -> str:
        return "Respuesta generada mediante reglas deterministas de consentimiento."

def get_llm_adapter(provider: Optional[str] = None, api_key: Optional[str] = None) -> BaseLLMAdapter:
    prov = (provider or os.getenv("LLM_PROVIDER", "ollama")).lower().strip()
    key = api_key or os.getenv("GEMINI_API_KEY", "")

    if prov == "gemini" and key:
        return GeminiAdapter(api_key=key)
    elif prov == "ollama":
        return OllamaAdapter()
    return RulesOnlyAdapter()
