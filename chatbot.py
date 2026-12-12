print("Chatbot: Hi! Type 'bye' to exit")
while True:
    user = input("You: ").lower()
    if "hello" in user or "hi" in user:
        print("Chatbot: Hi! How are you?")
    elif "how are you" in user:
        print("Chatbot: I'm fine, thanks! What about you?")
    elif "bye" in user:
        print("Chatbot: Goodbye! Have a nice day!")
        break
    else:
        print("Chatbot: Sorry, I didn't understand.")
