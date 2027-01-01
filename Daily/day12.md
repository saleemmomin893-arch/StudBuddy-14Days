# Day 12 – Introduction to n8n

## 1. What is n8n?

n8n is a workflow automation platform that connects different applications, APIs and AI models to automate tasks.

## 2. What are Triggers?

Triggers start a workflow. In my project, I used the Manual Trigger to start the workflow whenever I click Execute Workflow.

## 3. What are Nodes?

Nodes are individual steps in a workflow. Each node performs a specific task.

My workflow contains:
- Manual Trigger
- HTTP Request
- Edit Fields
- Basic LLM Chain

## 4. What are JSON Items?

JSON items are structured data objects passed between workflow nodes. They contain information such as titles and text.

## 5. What are Expressions?

Expressions dynamically access and process data from previous nodes using syntax such as `{{ $json.title }}`.

## 6. What I Built Today

I created an n8n workflow that fetches an Artificial Intelligence article summary from Wikipedia, processes the data and sends it to an LLM to generate three StudyBuddy bullet points.

## 7. Learning Outcome

I learned how to connect API requests, process JSON data and integrate an AI model using a visual workflow in n8n.