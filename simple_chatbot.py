from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()


client = Anthropic()
conversation_history = []

while True:
    user_input = input("User (enter 'quit' to exit) : ")

    if user_input.lower() == "quit":
        print("Conversation ended.")
        break

    conversation_history.append({"role": "user", "content": user_input})

    response = client.messages.create(
        model="claude-3-haiku-20240307",
        messages=conversation_history,
        max_tokens=500
    )

    # Maybe do some error handling?
    assistant_response = response.content[0].text
    print(f"Assistant: {assistant_response}")
    conversation_history.append({"role": "assistant", "content": assistant_response})
