import os
from dotenv import load_dotenv, dotenv_values
from openai import OpenAI


def create_client():
    load_dotenv()
    api_key = os.getenv("OPENAI_API_KEY")
    return OpenAI(api_key=api_key)

def get_ai_response(client, messages):
    full_message = ""
    message = client.responses.create(
        model="gpt-4.1-mini",
        input=messages,
        stream=True,
    )
    for event in message:
        if event.type == "response.output_text.delta":
            print(event.delta, end="", flush=True)
            full_message += event.delta
    print("\n")
    return full_message

def get_chat_title(client, messages):
    message = client.responses.create(
        model="gpt-4.1-mini",
        input=messages,
        stream=False,
    )
    return message.output_text
