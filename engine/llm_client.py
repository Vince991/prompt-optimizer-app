import os
import google.generativeai as genai
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

class LLMClient:
    def __init__(self, api_key=None, base_url=None, model_name=None, provider="gemini"):
        self.provider = provider
        self.model_name = model_name
        self.api_key = api_key or os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY") # Default to env if not provided

        if self.provider == "gemini":
            if not self.api_key:
                # In a real app, this might handle the "System Built-in" logic differently,
                # e.g., fetching from a secure server. For now, we rely on env or passed key.
                pass
            genai.configure(api_key=self.api_key)
            self.model_name = self.model_name or "gemini-2.5-flash"
            
        elif self.provider == "custom":
            self.client = OpenAI(
                api_key=self.api_key,
                base_url=base_url
            )
            self.model_name = self.model_name or "gpt-3.5-turbo"

    def generate(self, prompt, temperature=0.7, max_tokens=1024, top_p=1.0, top_k=40):
        if self.provider == "gemini":
            generation_config = {
                "temperature": temperature,
                "max_output_tokens": max_tokens,
                "top_p": top_p,
                "top_k": top_k,
            }
            model = genai.GenerativeModel(self.model_name)
            try:
                response = model.generate_content(prompt, generation_config=generation_config)
                return response.text
            except Exception as e:
                # Check for ResourceExhausted (429)
                # Note: The exact exception class depends on the google-api-core version, 
                # but checking the string representation is a robust fallback if imports are tricky.
                if "429" in str(e) or "ResourceExhausted" in str(e):
                    return "Error: GLOBAL_QUOTA_EXCEEDED"
                return f"Error generating content with Gemini: {e}"

        elif self.provider == "custom":
            try:
                response = self.client.chat.completions.create(
                    model=self.model_name,
                    messages=[{"role": "user", "content": prompt}],
                    temperature=temperature,
                    max_tokens=max_tokens,
                    top_p=top_p,
                    # OpenAI doesn't standardly support top_k in chat completions in the same way, 
                    # or it's model dependent. We'll omit top_k for generic OpenAI compatibility to avoid errors.
                )
                return response.choices[0].message.content
            except Exception as e:
                return f"Error generating content with Custom API: {e}"
        
        return "Invalid Provider"
