import json
from datetime import datetime
import copy
import os
import pdb


def chat(ai, ai_name, messages, client):
    if len(messages) < 4:
        print("chat not save (too short)")
        return

    messages.append(
        {
            "role": "user",
            "content": "recap the conversation in 5 words"
        }
    )
    chat_title = ai.get_chat_title(client, messages)

    copy_messages = copy.deepcopy(messages)
    copy_messages.pop()
    for msg in copy_messages:
        if msg["role"] == "assistant":
            msg["role"] = f"{ai_name} - assistant"

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    # clean title in case file_name save error
    safe_title = "".join(c for c in chat_title if c.isalnum() or c in (" ", "-", "_")).rstrip()
    file_name = f"{timestamp}- chat - {safe_title}.json"

    #make sure ./chats exist for save
    os.makedirs("./chats", exist_ok=True)

    with open(f"./chats/{file_name}", 'w') as f:
        json.dump(copy_messages, f, indent=2)

def scan(content, file_name):
    with open(f"{file_name}", 'w') as f:
        json.dump(content, f, indent=2)

# def add_ai_name_in_chat(ai_name, messages):
#     if len(messages) < 4:
#         return print("ai name no added to messages - too short or exited too soon")
#     # make sure it is a independent copy, not another variable point to same object
#     copy_messages = copy.deepcopy(messages)

#     # rename assistant in conversation
#     for msg in copy_messages:
#         if msg["role"] == "assistant":
#             msg["role"] = f"{ai_name} - assistant"
#     return copy_messages
# def chat(chat_title, content):
#     if content == None or len(content) < 4:
#         return print("Chat not saved - too short or exited too soon")

#     timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
#     # clean title in case file_name save error
#     safe_title = "".join(c for c in chat_title if c.isalnum() or c in (" ", "-", "_")).rstrip()
#     file_name = f"{timestamp}- chat - {safe_title}.json"

#     #make sure ./chats exist for save
#     os.makedirs("./chats", exist_ok=True)

#     with open(f"./chats/{file_name}", 'w') as f:
#         json.dump(content, f, indent=2)
