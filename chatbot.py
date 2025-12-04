def chatbot_response(user_input):
    user_input = user_input.lower()

    if "hello" in user_input or "hi" in user_input:
        return "Hi! How can I help you today?"

    elif "how are you" in user_input:
        return "I'm doing great! Thanks for asking "

    elif "what is your name" in user_input:
        return "I'm CodeAlpha Simple Chatbot"

    elif "bye" in user_input or "goodbye" in user_input:
        return "Goodbye! Have a great day! "

    elif "thanks" in user_input or "thank you" in user_input:
        return "You're welcome!"

    else:
        return "Sorry, I don't understand that. Can you ask something else?"


print("Simple Chatbot Activated! (type 'bye' to exit)\n")

while True:
    user_text = input("You: ")

    response = chatbot_response(user_text)
    print("Bot:", response)

    if "bye" in user_text.lower():
        break
