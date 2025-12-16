import subprocess

def ask_phi3(prompt):
    result = subprocess.run(
        ["ollama", "run", "phi3"],
        input=prompt.encode(),
        stdout=subprocess.PIPE
    )
    return result.stdout.decode()

if __name__ == "__main__":
    print("Type 'exit' to quit.")
    while True:
        user_input = input("You: ")
        if user_input.lower() == "exit":
            break
        response = ask_phi3(user_input)
        print("Phi3:", response)
