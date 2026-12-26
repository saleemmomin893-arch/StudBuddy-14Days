
# Day 6/14 - Chat History and Memory

## Today's Learning

Today I learned how to build a terminal-based chatbot with conversation history using LangChain and Groq.

## Concepts Learned

1. SystemMessage
2. HumanMessage
3. AIMessage
4. Conversation history
5. Terminal chat loop
6. History trimming
7. Context management

## Project Implementation

Created studybuddy/chat.py with:

- chat(history, user_text) function
- StudyBuddy system persona
- Terminal-based chat loop
- Conversation history management
- History trimming function
- Reset and exit commands

## Experiment 1: Before Trimming

I told StudyBuddy:
- Name: Saleem
- Exam date: 15 January 2027

Observation:
StudyBuddy correctly remembered my name and exam date.

## Experiment 2: After First Trimming

I used the /trim command.

Observation:
StudyBuddy still remembered both details because they were available in recent conversation history.

## Experiment 3: After Additional Messages and Trimming

I discussed Artificial Intelligence and Deep Learning.

I trimmed the conversation again and asked about my name and exam date.

Observation:
StudyBuddy could no longer recall the information and asked me to provide it again.

## Final Conclusion

LLMs do not automatically remember previous API requests.

Conversation history must be sent with every request to maintain context.

Trimming history reduces token usage but can remove older information, causing the chatbot to forget previous details.

## Files Created

- studybuddy/chat.py
- daily/day06.md

## Status

Day 6 implementation and memory experiments completed.
