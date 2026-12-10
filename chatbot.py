def get_response(user_input):
    # Convert input to lowercase for easy matching
    text = user_input.lower().strip()

    if text in ["hi", "hello", "hey"]:
        return "Hi there! How can I help you today?"
    elif text in ["how are you", "how are you?"]:
        return "I'm doing great, thanks for asking! How about you?"
    elif text in ["what is your name", "who are you"]:
        return "I'm a simple rule-based Python Chatbot built for the CodeAlpha internship."
    elif text in ["help", "what can you do"]:
        return "You can greet me, ask how I am, ask my name, or say 'bye' to exit."
    elif text in ["thanks", "thank you"]:
        return "You're welcome!"
    elif text in ["bye", "exit", "quit"]:
        return "Goodbye! Have a great day!"
    else:
        return "Sorry, I didn't understand that. Type 'help' to see what I can do."

def start_chat():
    print("=== Basic Python Chatbot ===")
    print("Type 'bye' to end the conversation.\n")

    while True:
        user_message = input("You: ")
        reply = get_response(user_message)
        print(f"Bot: {reply}\n")

        if user_message.lower().strip() in ["bye", "exit", "quit"]:
            break

# Run the chatbot
if __name__ == "__main__":
    start_chat()
