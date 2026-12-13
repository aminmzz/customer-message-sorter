def categorize_message(message):
    message = message.lower()

    if "return" in message:
        return "Return request"
    elif "order" in message:
        return "Order inquiry"
    elif "price" in message:
        return "Product question"
    elif "delivery" in message or "arrive" in message:
        return "Delivery inquiry"
    else:
        return "Other inquiry"


messages = [
    "I want to return my shoes",
    "Where is my order?",
    "What is the PRICE?",
    "When will my delivery arrive?",
    "Hello!"
]

for message in messages:
    category = categorize_message(message)
    print(message, "->", category)
