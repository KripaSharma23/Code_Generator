import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("groq_key")
client = Groq(api_key=api_key)


def ask_llm(prompt):
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content
# llm model we used in our project is ---llama3-70b-8192
#  why we used this 
# used this model because llama3 70b model through groq API for code generation,debugging,refactoring and explanation tasks
# i selected this model because it provides strong reasoning and code generations capabilities with a large context window and fast interface through groq
# laptop is sending request and receiving the response