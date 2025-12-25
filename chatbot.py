# chatbot.py

def get_reply(user_message):
    msg = user_message.lower()

    if "hello" in msg or "hi" in msg:
        return "Hello! Welcome to our store."

    if "delivery" in msg:
        return "Delivery takes 3 to 5 days."

    if "payment" in msg:
        return "We support UPI, Cards, and Cash on Delivery."

    return "Sorry, I didn't understand. Please ask again."
