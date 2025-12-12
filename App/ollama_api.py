import requests
import subprocess
import time
from ollama import chat
from pick import pick

ollama_process = None

def is_ollama_running():
    try:
        r = requests.get("http://localhost:11434/api/tags", timeout=1)
        return r.status_code == 200
    except:
        return False

def get_models():
    try:
        response = requests.get("http://localhost:11434/api/tags", timeout=5)
        if response.status_code == 200:
            data = response.json()
            models = [ n['name'] for n in data.get("models", [])]
            return models
    except Exception as e:
        print(f"Error getting models: {e}")
        return []

def select_model():
    models = get_models()
    if not models:
        print("No model available.")
        return None
    title = "Select Ollama model"
    selected_model, index = pick(models, title)
    return selected_model

def create_client(model_name=None):
    if not is_ollama_running():
        if not start_ollama():
            raise Exception("Failed to start Ollama server")

    if not model_name:
        model_name = select_model()
        if not model_name:
            raise Exception("No model selected")

    return {"model": model_name, "base_url": "http://localhost:11434"}


def start_ollama(timeout=10):
    global ollama_process
    try:
        print("Starting Ollama server...")
        ollama_process = subprocess.Popen(
            ['ollama', 'serve'],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )

        start_time = time.time()

        while time.time() - start_time < timeout:
            if is_ollama_running():
                print("Ollama server running")
                return True

            print("Trying to connect...")
            time.sleep(0.3)

        print("Error: Ollama did not start within timeout.")
        return False

    except Exception as e:
        print(f"Error starting Ollama: {e}")
        return False


def stop_ollama(timeout=10):
    global ollama_process
    if ollama_process:
        try:
            print("Stopping Ollama server...")
            ollama_process.terminate()

            start_time = time.time()
            while time.time() - start_time < timeout:
                if not is_ollama_running():
                    print("Ollama server stopped")
                    return True

                print("Still running...")
                time.sleep(0.3)

            print("Failed to stop Ollama within timeout.")
            return False

        except Exception as e:
            print(f"Error stopping Ollama: {e}")
            return False

def get_ai_response(client, messages):
    try:
        stream = chat(
            model = client["model"],
            messages = messages,
            stream = True,
            )
        in_thinking = False
        content = ""
        thinking = ""
        for chunk in stream:
            if chunk.message.thinking:
                if not in_thinking:
                    in_thinking = True
                    print("Thinking:\n", end="", flush=True)
                print(chunk.message.thinking, end="" , flush=True)
                thinking += chunk.message.thinking
            elif chunk.message.content:
                if in_thinking:
                    in_thinking = False
                    print("\n\nAnswer:\n", end="", flush=True)
                print(chunk.message.content, end="", flush=True)
                content += chunk.message.content
        print("\n")
        return content
    except Exception as e:
        print(f"Error getting AI response: {e}")
        return "Sorry, I encountered a error processing your request."

def get_chat_title(client, messages):
    try:
        response = requests.post(
            f"{client['base_url']}/api/chat",
            json={
                "model": client["model"],
                "messages": messages,
                "stream": False
            },
        )

        if response.status_code == 200:
            return response.json()["message"]["content"]
        else:
            raise Exception(f"Ollama API error: {response.status_code}")

    except Exception as e:
        print(f"Error getting AI response: {e}")
        return "Sorry, I encountered a error processing your request."
