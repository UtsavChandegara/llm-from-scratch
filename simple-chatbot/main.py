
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
    # makethe message lowercase 
    messageLower = message.lower() #check if the message contains any greeting words and spilt every words
    tokens = re.findall(r"\w+|[^\w\s]", messageLower)

    if any(word in greeting for word in tokens):
        return "Hello! How can I help you today"
    
print(get_simple_chat_response("hello, there"))



