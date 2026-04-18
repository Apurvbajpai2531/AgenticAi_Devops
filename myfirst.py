from ollama import chat
# Simple tool
def calculator(expression):
    try:
        return str(eval(expression))
    except:
        return "Error"
def agent(query):
    if "calculate" in query:
        expr = query.replace("calculate", "").strip()
        return calculator(expr)
  
    response = chat(
        model='tinyllama',
        messages=[
            {"role": "user", "content": query}
        ]
    )

    return response['message']['content']

while True:
    user_input = input("You: ")
    print("Agent:", agent(user_input))