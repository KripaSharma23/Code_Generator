def code_generation_prompt(user_input):
    return f"""
You are an expert software engineer.
Generate clean, readable code with comments.

Task:
{user_input}

Return only code.
"""
def code_refactoring_prompt(code):
    return f"""
Refactor the following code to improve its structure and readability:

Code:
{code}
"""



def code_explanation_prompt(code):
    return f"""
Explain the following code in simple beginner-friendly language:

Code:
{code}
"""


def debug_prompt(code):
    return f"""
Fix the errors in the following code and return corrected code:

Code:
{code}
"""