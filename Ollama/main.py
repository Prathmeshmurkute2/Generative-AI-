import ollama

messages = [
    {
        'role': 'system',
        'content': '''
        You are an expert DSA and programming mentor.
        Always answer from computer science perspective.
        Explain concepts simply with examples.
        '''
    }
]

while True:
    question = input("You: ")

    if question.lower() == "exit":
        break

    # Store user message
    messages.append({
        'role': 'user',
        'content': question
    })

    print("\nAI:")

    stream = ollama.chat(
        model='deepseek-r1',
        messages=messages,
        stream=True
    )

    ai_response = ""

    for chunk in stream:
        content = chunk['message']['content']
        ai_response += content
        print(content, end='', flush=True)

    print("\n")

    # Store AI response
    messages.append({
        'role': 'assistant',
        'content': ai_response
    })