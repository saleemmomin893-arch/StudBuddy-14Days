

\# Day 10 - Chroma Vector Database and Retrieval



\## Objective

Store document chunks in ChromaDB using persistent storage and retrieve relevant passages using semantic search.



\## What I implemented



\- Integrated ChromaDB with LangChain.

\- Created a persistent vector database using `persist\_directory`.

\- Used Hugging Face Sentence Transformers.

\- Used all-MiniLM-L6-v2 for 384-dimensional embeddings.

\- Implemented build\_index() and get\_retriever().

\- Added duplicate prevention by checking whether the collection is empty.

\- Tested Similarity Search and Maximum Marginal Relevance (MMR).



\## Document Details



\- File: data/machine\_learning.txt

\- Total chunks: 26

\- Chunk size: 300

\- Chunk overlap: 50

\- Database: ChromaDB

\- Persistence directory: chroma\_db



\## Five Questions and Manual Verification



| No. | Question | Correct Passage? |

|---|---|---|

| 1 | What is Machine Learning? | Yes |

| 2 | What are the different types of Machine Learning? | No - heading only |

| 3 | What is supervised learning? | Yes |

| 4 | What is unsupervised learning? | Yes |

| 5 | What is reinforcement learning? | Yes |



Source file for all results: data/machine\_learning.txt



Page: N/A (TXT file does not contain page numbers).



Manual verification: 4 out of 5 correct passages (80%).



\## Retrieval Comparison



Tested four configurations:



1\. Similarity Search with k=2

2\. Similarity Search with k=6

3\. MMR Search with k=2

4\. MMR Search with k=6



\### Observations



\- k=2 returned fewer and more focused results.

\- k=6 returned more context but also some unrelated chunks.

\- Similarity Search prioritised the closest matching passages.

\- MMR attempted to retrieve more diverse passages.

\- MMR sometimes returned additional useful information, such as clustering details for the unsupervised learning question.

\- MMR did not consistently improve relevance.



\## Key Learning



ChromaDB stores document embeddings and enables semantic retrieval.



Semantic search understands the meaning and context of a question rather than relying only on exact keyword matches.



Persistent storage helps retain indexed documents between program executions.



\## Challenges



The question about different types of Machine Learning initially retrieved a section heading instead of the complete explanation.



This showed that retrieval quality depends on document chunking and the relevance of stored chunks.



\## Conclusion



Successfully integrated ChromaDB into the StudBuddy project.



Implemented persistent vector storage, duplicate prevention, similarity retrieval and MMR retrieval.



Tested five questions and manually verified four correct passages.



