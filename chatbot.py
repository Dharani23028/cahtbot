# Basic Chatbot
# A simple rule-based console chatbot implemented in Python.


def greet_user():
    """Display a welcome message to the user."""
    print("Welcome to Basic Chatbot!")
    print("Type your message and I will respond. Type 'bye' to exit.")


def get_response(user_input):
    """Generate a chatbot response based on normalized user input."""
    if user_input == "":
        return "Please enter a message."
    elif user_input == "hello":
        return "Hi! Nice to meet you."
    elif user_input == "hi":
        return "Hello! How can I help you?"
    elif user_input == "how are you":
        return "I'm fine, thanks! How about you?"
    elif user_input == "what is your name":
        return "I'm a simple Python chatbot."
    elif user_input == "who created you":
        return "I was created using Python."
    elif user_input == "thank you" or user_input == "thanks":
        return "You're welcome!"
    elif user_input == "bye":
        return "Goodbye! Have a great day!"
    else:
        return "Sorry, I don't understand that. Please try another question."


def chat():
    """Run the chat loop until the user says 'bye'."""
    greet_user()
    while True:
        raw_input_text = input("You: ")
        normalized_input = raw_input_text.strip().lower()
        response = get_response(normalized_input)
        print(f"Chatbot: {response}")
        if normalized_input == "bye":
            break


def main():
    """Main entry point for the chatbot program."""
    chat()


if __name__ == "__main__":
    main()
