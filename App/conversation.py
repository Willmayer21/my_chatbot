import anthropic_api
import openai_api
import ollama_api
import json
import save
import requests
from datetime import datetime
from prompts import TEACHER

def get_user_input(personality):
    user_input = input(f"******** Talk to {personality} ********\n******** Talk to {personality} ********\n******** Talk to {personality} ********\n")
    while user_input == "":
        user_input = input("Enter a valid message\n")
    else:
        return user_input


def main(selected_ai, personality, data=None):

    modules = {
    "OpenAi_api": openai_api,
    "Anthropic_api": anthropic_api,
    "Ollama": ollama_api
    }

    ai = modules[selected_ai]
    client = ai.create_client()
    messages = []

    if personality == "Coder":
        sys_text = f"Your name is Cod. You are assisting with a Python project. Here is the current code base structure and content: {str(data)}"
    elif personality == "Teacher":
        sys_text = TEACHER
        sys_text += f"this is what we already worked on: {str(data)}"
    else:
        sys_text = "your name is New"




    if selected_ai in ("OpenAi_api", "Ollama"):
        messages.append(
            {
                "role": "system",
               "content": sys_text
            }
        )

    while True:
        user_input = get_user_input(personality)
        if user_input in ["quit", "exit", "q"]:
            break

        messages.append(
            {
                "role": "user",
                "content": user_input
            }
        )

        if selected_ai == "Anthropic_api":
            ai_answer = ai.get_ai_response(client, messages, system=sys_text)
        else:
            ai_answer = ai.get_ai_response(client, messages)

        messages.append(
            {
                "role": "assistant",
                "content": ai_answer
            }
        )

    save.chat(ai, selected_ai, messages, client)
