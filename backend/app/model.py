"""
model.py - Ollama Model Handler
This file connects to Ollama and generates responses
"""

import requests
import json

class ChatModel:
    """
    Manages communication with Ollama running locally
    Ollama API runs on http://localhost:11434
    """
    
    def __init__(self):
        print("🤖 Connecting to Ollama...")
        
        # Ollama API endpoint
        self.ollama_url = "http://localhost:11434/api/generate"
        
        # Which model to use (change this to use different models)
        self.model_name = "qwen3:0.6b"  # Change to: "neural-chat", "zephyr", "phi", etc.
        
        # Test if Ollama is running
        try:
            response = requests.get("http://localhost:11434/api/tags", timeout=2)
            models = response.json()["models"]
            model_names = [m["name"] for m in models]
            print(f"✅ Ollama running!")
            print(f"   Available models: {', '.join(model_names)}")
            print(f"   Using: {self.model_name}")
        except Exception as e:
            print(f"⚠️ Warning: Could not connect to Ollama")
            print(f"   Error: {e}")
            print(f"   Make sure to run: ollama serve")
    
    def generate_response(self, prompt: str, max_length: int = 150) -> str:
        """
        Send a prompt to Ollama and get a response
        
        Args:
            prompt (str): The user's message
            max_length (int): Maximum tokens to generate
        
        Returns:
            str: The model's response
        """
        try:
            # Make POST request to Ollama API
            response = requests.post(
                self.ollama_url,
                json={
                    "model": self.model_name,
                    "prompt": prompt,
                    "stream": False,  # False = wait for full response (True = streaming)
                    "options": {
                        "temperature": 0.7,      # 0.0-1.0: lower = more consistent, higher = more creative
                        "top_p": 0.9,            # Nucleus sampling for diversity
                        "num_predict": max_length,  # Max tokens to generate
                    }
                },
                timeout=60  # Give model up to 60 seconds
            )
            
            # Check if request succeeded
            if response.status_code == 200:
                result = response.json()
                generated_text = result.get("response", "")
                
                if not generated_text:
                    return "Model generated no response. Try a different prompt."
                
                return generated_text.strip()
            else:
                return f"API Error {response.status_code}: {response.text}"
                
        except requests.exceptions.Timeout:
            return "⏱️ Model is taking too long. Try a simpler question!"
        except requests.exceptions.ConnectionError:
            return "❌ Can't connect to Ollama. Make sure 'ollama serve' is running on port 11434!"
        except Exception as e:
            return f"❌ Error: {str(e)}"


# Global instance - reused across all requests
chat_model = None

def get_model():
    """
    Get or create the ChatModel instance
    This is called by the FastAPI endpoints
    """
    global chat_model
    if chat_model is None:
        chat_model = ChatModel()
    return chat_model
