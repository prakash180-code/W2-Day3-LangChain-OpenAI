from langchain_openai import ChatOpenAI

# Initialize the OpenAI model
llm = ChatOpenAI(model="gpt-4o-mini")

# Three different prompts
prompts = [
    "What is LangChain? Explain in simple terms.",
    "Explain how a Trial Balance works with a small example.",
    "A company has 100 transactions every day. Explain how AI and automation can help an accounting team process and review these transactions efficiently."
]

# Send prompts and print responses
for i, prompt in enumerate(prompts, 1):
    print(f"\n{'='*50}")
    print(f"RUN {i}")
    print(f"PROMPT: {prompt}")
    print("\nRESPONSE:")

    response = llm.invoke(prompt)
    print(response.content)