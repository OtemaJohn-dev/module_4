import streamlit as st
from dotenv import dotenv_values
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage



config = dotenv_values(".env")

system_message = SystemMessage(
    content="You are a helpful medical assistant. Answer the patient's questions based on their medical history and current symptoms."
)

if "llm" not in st.session_state:
    llm = ChatGroq(
        api_key=config["GROQ_API_KEY"],
        model=config["GROQ_API_MODEL"],
        temperature=0.2,
        max_tokens=131_072,
    )
    st.session_state.llm = llm
else:
    llm = st.session_state.llm

if "patient_messages" not in st.session_state:
    st.session_state.patient_messages = [system_message]
    
for pat_message in st.session_state.patient_messages:
    if isinstance(pat_message, HumanMessage):
        with st.chat_message("role"):
            st.write(pat_message.content)
    elif isinstance(pat_message, AIMessage):
        with st.chat_message("assistant"):
            st.write(pat_message.content)
            

def generate_pat_response():
    """Generate a response from the AI assistant based on the patient's 
    messages."""
    pat_message = st.session_state.patient_messages + system_message
    response = AIMessage(
        content="This is a placeholder response from the AI assistant."
                         )
    st.session_state.patient_messages.append(response)
    return response


if prompt := st.chat_input("How can I help you?"):
    st.session_state.patient_messages.append(HumanMessage(content=prompt))
    response = generate_pat_response()
    st.rerun()