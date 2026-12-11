
import streamlit as st

from chatbot import (
    MODEL_NAME,
    create_client,
    create_chat,
    get_messages,
    stream_reply,
    history_to_json,
    history_from_json,
    ChatbotError
)

st.set_page_config(
    page_title="AI Python Tutor",
    page_icon="🎓",
    layout="wide"
)

if "chat" not in st.session_state:
    try:
        st.session_state.client = create_client()
        st.session_state.chat = create_chat(
            st.session_state.client
        )
    except ValueError as error:
        st.error(str(error))
        st.stop()

if "usage" not in st.session_state:
    st.session_state.usage = None

st.title("AI Python Tutor")
st.caption("Your personal AI programming assistant")

with st.sidebar:
    st.header("Settings")
    st.caption(MODEL_NAME)

    if st.button("New Chat"):
        st.session_state.chat = create_chat(
            st.session_state.client
        )
        st.session_state.usage = None

    uploaded_file = st.file_uploader(
        "Import conversation",
        type=["json"]
    )

    if uploaded_file and st.button("Restore conversation"):
        try:
            history = history_from_json(
                uploaded_file.getvalue().decode("utf-8")
            )

            st.session_state.chat = create_chat(
                st.session_state.client,
                history
            )

            st.session_state.usage = None
            st.success("Conversation restored.")

        except ValueError:
            st.error("Invalid conversation file.")

# Display previous messages
for message in get_messages(st.session_state.chat):

    role = (
        "assistant"
        if message["role"] == "model"
        else "user"
    )

    with st.chat_message(role):
        st.markdown(message["content"])

prompt = st.chat_input("Ask a Python question...")

if prompt:
    st.session_state.usage = None

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        try:
            result = {}

            def stream_with_indicator():

                reply = stream_reply(
                    st.session_state.chat,
                    prompt,
                    result
                )

                with st.spinner("Thinking..."):
                    first_chunk = next(reply, None)

                if first_chunk is not None:
                    yield first_chunk

                yield from reply


            answer = st.write_stream(stream_with_indicator())
            

            st.session_state.usage = result.get("usage")

            if not answer:
                st.warning("No text response received.")

        except ChatbotError as error:
            st.error(str(error))

with st.sidebar:
    st.divider()
    st.subheader("Last request token usage")

    usage = st.session_state.usage

    if usage:
        st.metric("Input tokens", usage.prompt_token_count or 0)
        st.metric("Output tokens", usage.candidates_token_count or 0)
        st.metric("Thinking tokens", usage.thoughts_token_count or 0)
        st.metric("Total tokens", usage.total_token_count or 0)

    st.download_button(
        "Export conversation",
        data=history_to_json(st.session_state.chat),
        file_name="history.json",
        mime="application/json"
    )

    st.divider()

    with st.expander("How to use"):
        st.markdown("""
        **New Chat**

        Start a fresh conversation.

        **Export Conversation**

        Save your conversation as a JSON file.

        **Import Conversation**

        Upload a saved JSON file and click
        Restore conversation.

        **Conversation History**

        Scroll up to view previous messages.

        **Token Usage**

        View token consumption for your
        latest request.
        """)
