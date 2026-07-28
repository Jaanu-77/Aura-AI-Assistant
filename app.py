import streamlit as st
from langchain_community.llms import Ollama

# 1. Page Configuration
st.set_page_config(page_title="Custom AI Assistant", page_icon="🤖")
st.title("🤖 Aura")
st.caption("Powered by Python, LangChain & Local Llama 3")

# 2. Load Local LLM via Ollama
@st.cache_resource
def load_llm():
    return Ollama(model="llama3")

try:
    llm = load_llm()
except Exception as e:
    st.error("Could not connect to the Ollama model. Please check if Ollama is running.")

# 3. Chat History Setup
if "messages" not in st.session_state:
    st.session_state["messages"] = [
     {"role": "assistant", "content": "Hello! I am Your Custom AI Assistant.How can i help you?"}
    ]

# 4. Display Chat History
for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

# 5. User Input & AI Response
if prompt := st.chat_input("Type Your Question here..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.chat_message("user").write(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = llm.invoke(prompt)
                st.write(response)
                st.session_state.messages.append({"role": "assistant", "content": response})
            except Exception as e:
                st.error(f"Error: {e}")