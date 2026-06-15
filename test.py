from ai_explainer import explain_code

code = """
for i in range(5):
    print(i)
"""

result = explain_code(code)
print(result)