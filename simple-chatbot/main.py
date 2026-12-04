import re
import random
import time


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
    

def stream_response(response):
    words = response.split()
    for word in words:
        yield word
        time.sleep(0.2)

"""
1.
def stream_response(response):
    words = response.split()
    print("Chatbot:", end=" ", flush=True)
    for word in words:
        print(word, end=" ", flush=True)
        time.sleep(0.2)
    print()

"""
def stream_chat_events(response):
    yield("start","")

    for word in stream_response(response):
        yield("word",word)

    yield("done","")


if __name__ == "__main__":
    print("Welcome. Chatbot started! Type 'quit' or 'exit' to stop.\n")

    while True:
        get_input = input("You :")

        if get_input.lower().strip() in ('exit', 'quit'):
            print("Chatbot : Goodbye.")
            break

        else:
            response = get_simple_chat_response(get_input)
            for event, data in stream_chat_events(response):
                if event == 'start':
                    print("chatbot :", end=" ", flush=True)
                elif event == 'word':
                    print(data, end=" ", flush=True)
                elif event == 'done':
                    print()

            """
            1.
            stream_response(response)
            """