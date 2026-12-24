import streamlit as st

from main import create_agent_executor


@st.cache_resource
def get_agent_executor():
    return create_agent_executor()


st.set_page_config(page_title="Research Assistant", page_icon="🔎")
st.title("Research Assistant")
st.caption("Ask a question to search the web or get current weather information.")

if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    st.header("About")
    st.write(
        "This assistant uses web search and, when configured, current weather data."
    )
    if st.button("Clear conversation"):
        st.session_state.messages = []
        st.rerun()

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

question = st.chat_input("What would you like to know?")
if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            result = get_agent_executor().invoke({"input": question})
        answer = result["output"]
        st.markdown(answer)
    st.session_state.messages.append({"role": "assistant", "content": answer})
