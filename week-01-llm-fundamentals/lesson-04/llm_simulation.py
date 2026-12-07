# A simple simulation of an LLM-powered application
def fake_llm(prompt):
    print("LLM received:", prompt)

    # Simulated response, not a real LLM
    return "Python is a programming language."

# User input
user_prompt = input("Ask your question: ")

# Send the prompt to our simulated LLM
response = fake_llm(user_prompt)

# Display the response
print("AI Response:", response)
