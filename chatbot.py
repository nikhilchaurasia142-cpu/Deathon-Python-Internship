def get_reply(message):
    message = message.lower().strip()

    if message in ["hello", "hi", "hey"]:
        return "Hello! How can I help you?"
    elif "your name" in message or "who are you" in message:
        return "I am a simple rule-based Python assistant."
    elif "python" in message:
        return "Python is a popular programming language."
    elif "college" in message:
        return "All the best for your studies!"
    elif "help" in message:
        return "You can ask me about Python, my name, or college."
    elif message in ["bye", "exit", "quit"]:
        return "Goodbye!"
    else:
        return "Sorry, I do not know that yet. Try asking about Python or say help."

def main():
    print("=== PYTHON TERMINAL ASSISTANT ===")
    print("Type 'bye' to exit.")

    while True:
        user_message = input("\nYou: ")
        reply = get_reply(user_message)
        print("Bot:", reply)

        if user_message.lower().strip() in ["bye", "exit", "quit"]:
            break

if __name__ == "__main__":
    main()
