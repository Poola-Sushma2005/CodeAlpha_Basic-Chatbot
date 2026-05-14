# =====================================
# BASIC CHATBOT
# CodeAlpha Internship Project
# =====================================

print("🤖 Welcome to Basic Chatbot!")
print("Type 'bye' to end the conversation.\n")

while True:

    # Take user input
    user_message = input("You: ").lower()

    # Chatbot responses
    if user_message == "hello":
        print("Bot: Hi!")

    elif user_message == "hi":
        print("Bot: Hello!")

    elif user_message == "how are you":
        print("Bot: I'm fine, thanks!")

    elif user_message == "what is your name":
        print("Bot: I am a Python Chatbot.")

    elif user_message == "what can you do":
        print("Bot: I can chat with you and answer simple questions.")

    elif user_message == "bye":
        print("Bot: Goodbye!")
        break

    else:
        print("Bot: Sorry, I don't understand that.")