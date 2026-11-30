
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
    messageLower = message.lower()                      #check if the message contains any greeting words and spilt every words
    
    tokens = re.findall(r"\w+|[^\w\s]", messageLower)   # \w+ matches whole words/numbers
                                                        # | means OR
                                                        # [^\w\s] matches any single character that is NOT a word character and NOT a space

    if any(word in greeting for word in tokens):
        return "Hello! How can I help you today"
    
print(get_simple_chat_response("hello, there"))



