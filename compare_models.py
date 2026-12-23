
import time
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

load_dotenv()

models = {
    "Groq Cloud": ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=0
    ),
    "Ollama Local": ChatOllama(
        model="llama3.2:1b",
        temperature=0
    )
}

prompts = [
    "Explain machine learning in simple words.",
    "A student studies 2 hours daily for 7 days. Calculate total hours.",
    "Write Python code to check whether a number is even or odd."
]

for name, model in models.items():
    print("\n==========", name, "==========")

    for i, prompt in enumerate(prompts, 1):
        start = time.perf_counter()

        try:
            response = model.invoke(prompt)
            elapsed = time.perf_counter() - start

            print("\nQuestion:", prompt)
            print("Answer:", response.content)
            print("Response time:", round(elapsed, 2), "seconds")

        except Exception as e:
            print("Error:", e)
