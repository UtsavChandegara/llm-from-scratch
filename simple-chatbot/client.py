import requests

API_URL = "http://127.0.0.1:8000/chat"

user_input = input("Enter the message:")

post_request = {"message": user_input}

response = requests.post(
    API_URL,
    json=post_request,
    stream = True
)

event_name = ""
event_data = ""

for line in response.iter_lines():
    line = line.decode("utf-8")

    if line.startswith("event:"):
        event_name = line.removeprefix("event:").strip()

    elif line.startswith("data:"):
        event_data = line.removeprefix("data:").strip()

    elif line == "":
        if event_name == 'start':
            print("chatbot :", end=" ", flush=True)
            event_name = ""
            event_data = ""

        elif event_name == 'word':
            print(event_data, end=" ", flush=True)
            event_name = ""
            event_data = ""

        elif event_name == 'done':
            print()
            event_name = ""
            event_data = ""