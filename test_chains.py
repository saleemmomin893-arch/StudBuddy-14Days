from studybuddy.llm import get_llm

llm = get_llm()

response = llm.invoke("Explain LangChain chains in simple words.")

print("\n========== Chain Test ==========")
print(response.content)