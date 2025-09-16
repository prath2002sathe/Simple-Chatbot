# simple_chatbot.py

def get_response(user_input):
    user_input = user_input.lower()

    if "hello" in user_input or "hi" in user_input:
        return "Hello! How can I help you today?"
    elif "how are you" in user_input:
        return "I'm just a bot, but I'm doing great!"
    elif "your name" in user_input:
        return "I'm SimpleBot, your friendly chatbot."
    elif "bye" in user_input or "exit" in user_input:
        return "Goodbye! Have a nice day."
    else:
        return "Sorry, I don't understand that."

def run_chatbot():
    print("Welcome to SimpleBot! Type 'bye' or 'exit' to quit.")
    
    while True:
        user_input = input("You: ")
        response = get_response(user_input)
        print(f"SimpleBot: {response}")
        
        if user_input.lower() in ["bye", "exit"]:
            break

if __name__ == "__main__":
    run_chatbot()
