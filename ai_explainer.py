from ollama import chat

def explain_code(code):

    prompt = f"""
    Analyze this code.

    Rules:
    - Keep answer under 150 words.
    - Explain each line in one short sentence.
    - Mention syntax errors only if present.
    - Mention logical errors only if present.
    - Give at most 2 suggestions.
    - Do not rewrite the code.

    Code:
    {code}
    """

    response = chat(
        model="llama3.2",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]