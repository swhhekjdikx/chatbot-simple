responses = {
    "hello": "Hi there!",
    "how are you": "I'm good, thanks!",
    "bye": "Goodbye!"
}

def chatbot():
    while True:
        user_input = input("你: ").lower()
        if user_input == 'quit':
            break
        response = next((resp for key, resp in responses.items() if key in user_input), "Sorry, I don't understand.")
        print(f"Bot: {response}")

chatbot()
