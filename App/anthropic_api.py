import os
from dotenv import load_dotenv
import anthropic

def create_client():
    load_dotenv()
    api_key = os.getenv("ANTHROPIC_API_KEY")
    return anthropic.Anthropic(api_key=api_key)

def get_ai_response(client, messages, system=None):
    full_message = ""
    with client.messages.stream(
        model="claude-sonnet-4-20250514",
        max_tokens=1000,
        messages=messages,
        system=system
    ) as stream:
        for text in stream.text_stream:
            print(text, end="", flush=True)
            full_message += text
        print("\n")
    return full_message


# def main():
#     client = create_client()

#     converstation_starter = input("Start the conversation: ")
#     while converstation_starter == "":
#         converstation_starter = input("Please enter a valid message: ")

#     messages=[{"role": "user", "content": converstation_starter}]

#     while True:
#         ai_answer = get_ai_response(client, messages)
#         print("ai_answer: ", ai_answer)

#         messages.append({"role": "assistant", "content": ai_answer})

#         user_input = input("Enter your message: ")
#         while user_input == "":
#             user_input = input("Please enter a valid message: ")

#         if user_input.lower() in ["exit", "q", "quit"]:
#             break
#         else:
#             messages.append({"role": "user", "content": user_input})

# if __name__ == "__main__":
#     main()
