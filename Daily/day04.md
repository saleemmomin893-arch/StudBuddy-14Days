

\# Day 4 - Building LLM Chains and Workflows



\## Objective

Learn how to connect multiple LLM operations using LangChain.



\## Concepts Learned

1\. ChatPromptTemplate

2\. StrOutputParser

3\. RunnablePassthrough

4\. LLM Chains

5\. Sequential Workflows

6\. Batch Processing



\## Implementation

Created `studybuddy/chains.py`.



\### Chain 1: Explain Chain

\- Accepts topic and student level.

\- Generates a detailed explanation.



\### Chain 2: Study Chain

\- Uses the explanation from Chain 1.

\- Generates exactly three revision points.



\## Batch Processing

Created `test\_batch.py`.



Successfully processed:

\- Machine Learning

\- DBMS

\- Operating Systems



\## Testing

\- Chains imported successfully.

\- Explanation generation successful.

\- Batch processing successful.

\- All three topic outputs generated.



\## Learning Outcome

Learned to connect multiple LLM operations and process multiple inputs using LangChain.



\## Status

\- \[x] Created LangChain chains.

\- \[x] Tested explanation chain.

\- \[x] Tested revision chain.

\- \[x] Tested batch processing.



