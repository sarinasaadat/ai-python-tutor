
from chatbot import (
    create_client,
    create_chat,
    get_messages,
    save_history,
    load_history,
    stream_reply,
    ChatbotError
)


def main():
    client = create_client()
    chat = create_chat(client)

    print("Welcome to AI Python Tutor!")
    print("Type 'exit' to end the conversation.")

    while True:
        prompt = input("\nYou: ").strip()

        if not prompt:
            continue

        if prompt.lower() == "exit":
            print("Goodbye!")
            break

        if prompt.lower() == "/reset":
            chat = create_chat(client)
            print("Conversation reset successfully.")
            continue

        if prompt.lower() == "/history":
            for message in get_messages(chat):
                print(f"{message['role']}: {message['content']}")
            continue

        if prompt.lower() == "/save":
            try:
                save_history(chat)
                print("Conversation saved successfully.")
            except OSError:
                print("Unable to save conversation.")
            continue

        if prompt.lower() == "/load":
            try:
                history = load_history()
                chat = create_chat(client, history)

                print("Conversation restored successfully.")

            except FileNotFoundError:
                print("No saved conversation found.")

            except (ValueError, OSError):
                print("Unable to load conversation.")

            continue

        try:
            result = {}

            print("AI: ", end="", flush=True)

            for text in stream_reply(chat, prompt, result):
                print(text, end="", flush=True)

            print()

            usage = result.get("usage")

            if usage:
                print("\n--- Token Usage ---")
                print(f"Input: {usage.prompt_token_count}")
                print(f"Output: {usage.candidates_token_count}")
                print(f"Thinking: {usage.thoughts_token_count}")
                print(f"Total: {usage.total_token_count}")

        except ChatbotError as error:
            print(f"\nError: {error}")


if __name__ == "__main__":
    main()
