user_input = input("You: ").lower()

if "happy" in user_input or "great" in user_input:
    print("Bot: That's awesome to hear! What's making your day good?")
elif "sad" in user_input or "down" in user_input:
    print("Bot: I'm sorry you're feeling that way. Want to talk about it?")
elif "angry" in user_input:
    print("Bot: Take a deep breath. I'm here to listen.")
else:
    print("Bot: Got it. Tell me more.")