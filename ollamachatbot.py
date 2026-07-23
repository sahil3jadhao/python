import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_ollama import OllamaLLM

# Prompt Template
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant. Please respond to the question asked."),
    ("user", "{question}")
])

# Streamlit UI
st.title("🤖 My GPT Chatbot")

input_text = st.text_input("What question is on your mind?")

# Load Ollama Model
llm = OllamaLLM(model="gemma2:2b")

# Output Parser
output_parser = StrOutputParser()

# Create Chain
chain = prompt | llm | output_parser

# Display Response
if input_text:
    response = chain.invoke({"question": input_text})
    st.write(response)