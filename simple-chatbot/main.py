import re
import random

greeting = [
    "hello",
    "hi",
    "hey",
    "morning",
    "afternoon",
    "evening"
]

def get_simple_chat_response(message):
    clean_text = re.sub(r"[^a-z\s]", "", message.lower()) # string of lower character, remove every special character.
    tokens = clean_text.split() # list of seperate tokens
    

    if any(word in greeting for word in tokens):
        return "Hello! How can I help you today"

    if clean_text.startswith("i feel"):
        feeling = clean_text.removeprefix('i feel ')
        response = f"Why do you feel {feeling}?"
        return response

    if "my" in tokens:
        my_index = tokens.index("my")
        if len(tokens)> my_index+1 :
            subject_index = my_index + 1
            thing = tokens[subject_index]
            response = f"Tell me more about your {thing}"
            return response

    if "worried" in tokens:
        return "How long have you been worried about this?"

    return get_random_continuation()


def get_random_continuation():
    response = [
        "Please go on.",
        "Can you tell me more about that?",
        "Tell me more.",
        "How does that make you feel?"
    ]
    return random.choice(response)

print(get_simple_chat_response("I am happy"))

