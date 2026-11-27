def respond(message):
    text = message.lower().strip()
    if any(word in text for word in ("hello", "hi", "hey")):
        return "Hello! How can I help you?"
    if "network" in text:
        return "A mobile network connects devices through wireless access points and core network services."
    if "battery" in text or "power" in text:
        return "Try reducing background activity, screen brightness and frequent refreshes."
    if "help" in text:
        return "You can ask me about network, battery, or general mobile computing topics."
    return "Sorry, I did not understand. Please rephrase your question."

if __name__ == "__main__":
    print("Mobile Computing Chatbot (type 'exit' to stop)")
    while True:
        user = input("You: ")
        if user.lower().strip() == "exit":
            break
        print("Bot:", respond(user))
