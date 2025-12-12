import anthropic_api
import openai_api
import ollama_api
import conversation
import save
import scan
import load
import os
from pick import pick
import pdb


title = "Load something?"
options = ["Life", "App", "Chats", "No"]
option, index = pick(options, title)
if option == "App":
    scan_file = scan.main("../")
    save.scan(scan_file, "myScan.json")
    data = load.extract_content("myScan.json", "../")
elif option == "Life":
    scan_file = scan.main("../")
    save.scan(scan_file, "life.json")
    data = load.extract_content("life.json", "../")
elif option == "Chats":
    chat_dir = os.listdir("./chats")
    chats = [ f for f in chat_dir ]
    title = "Select chat:"
    options = chats
    option, index = pick(options, title)
    data = load.chat(option)
else:
    data = ""

title = "AI name"
personalities = ["Teacher", "Coder", "New"]
personality, index = pick(personalities, title)


title = "Pick an AI:"
options = ["OpenAi_api", "Anthropic_api", "Ollama"]

option, index = pick(options, title)


conversation.main(option, personality, data)
