import re

greeting = [
    "hello",
    "hi",
    "hey",
    "morning",
    "afternoon",
    "evening"
]

def get_simple_chat_response(message):
    clean_text = re.sub(r"[^a-z\s]", "", message.lower())
    tokens = clean_text.split()

    if any(word in greeting for word in tokens):
        return "Hello! How can I help you today"
    
print(get_simple_chat_response("hello, there."))

