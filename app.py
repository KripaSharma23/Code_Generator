# main streamlit file 
import streamlit as st
from llm import ask_llm
from prompts import (
    code_generation_prompt,
    code_refactoring_prompt,
    code_explanation_prompt,
    debug_prompt
)
from utils import format_code

# st.title("AI Code Assistant")

option = st.selectbox(
    "Choose Function",
    [
        "Generate Code",
        "Refactor Code",
        "Explain Code",
        "Debug Code"
    ]
)

user_input = st.text_area("Enter your code or request:")

if st.button("Run"):
    if option == "Generate Code":
        prompt = code_generation_prompt(user_input)
        result = ask_llm(prompt)
        st.code(format_code(result))

    elif option == "Refactor Code":
        prompt = code_refactoring_prompt(user_input)
        result = ask_llm(prompt)
        st.code(format_code(result))

    elif option == "Explain Code":
        prompt = code_explanation_prompt(user_input)
        result = ask_llm(prompt)
        st.write(result)

    elif option == "Debug Code":
        prompt = debug_prompt(user_input)
        result = ask_llm(prompt)
        st.code(format_code(result))