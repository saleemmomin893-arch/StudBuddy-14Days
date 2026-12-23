# Day 3 – Open and Closed AI Models

## 1. What I Learned
- Open-weight models allow access to model weights.
- Closed models do not make their weights publicly available.
- Groq provides cloud-based AI inference.
- Ollama runs AI models locally.
- LangChain connects applications with language models.

## 2. Models Compared

| Model | Provider | Type |
|---|---|---|
| GPT-OSS 120B | Groq | Cloud |
| Llama 3.2 1B | Ollama | Local |

## 3. Comparison Results

| Test | Groq | Ollama |
|---|---:|---:|
| Machine Learning | 1.93 sec | 16.36 sec |
| Calculation | 0.47 sec | 1.35 sec |
| Python Coding | 1.09 sec | 6.04 sec |
| Total | 3.49 sec | 23.75 sec |

## 4. What I Observed
- Groq was faster in all three tests.
- Both models explained machine learning correctly.
- Both models calculated the answer correctly.
- Both models generated Python code for even/odd checking.
- Groq provided more detailed explanations.
- Ollama ran locally without requiring a cloud API for inference.

## 5. Conclusion
Today I learned about open-weight and closed AI models.
I successfully connected Groq and Ollama using LangChain.
I compared both models using identical prompts and measured
their response times.