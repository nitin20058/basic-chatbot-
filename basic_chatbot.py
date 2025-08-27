# basic_chatbot.py
# A very simple rule-based chatbot you can run in a terminal.
# Run: python basic_chatbot.py

def respond(user_input: str) -> str:
    text = user_input.lower().strip()
    if text in {"hi", "hello", "hey"}:
        return "Hello! How can I help you today?"
    if "time" in text:
        return "I can't read your system clock here, but you can ask me anything else!"
    if "name" in text:
        return "I'm a tiny rule-based chatbot :)"
    if "help" in text or "support" in text:
        return "Sure — tell me what you need help with."
    if "bye" in text or "exit" in text or "quit" in text:
        return "Bye! Have a great day."
    # default fallback
    return "I'm still learning. Try saying 'hello', asking my 'name', or type 'bye' to exit."

def main():
    print("Basic Chatbot (type 'bye' to quit)")
    while True:
        try:
            user = input("You: ")
        except (EOFError, KeyboardInterrupt):
            print("\nBye!")
            break
        if user.lower().strip() in {"bye", "exit", "quit"}:
            print("Bot: Bye! Have a great day.")
            break
        print("Bot:", respond(user))

if __name__ == "__main__":
    main()