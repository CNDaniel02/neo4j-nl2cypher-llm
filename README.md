# Neo4j NL2Cypher LLM Query System

This project is a full-stack system designed to enable fast and intuitive querying of internal data using natural language.
Users can explore and retrieve insights from structured internal datasets without needing to understand database schemas,
query languages, or graph structures.

The system leverages LLMs and a graph database backend to translate natural language questions into executable queries,
retrieve relevant data, and summarize the results in human-readable form.

## 🎯 Project Motivation
In many real-world scenarios, internal data is stored in complex databases that are difficult for non-technical users to query.
This project aims to lower the barrier to internal data access by allowing users to interact with data using natural language.


## 🚀 Key Features
- Natural language → Cypher query generation using LLMs
- Automatic execution of Cypher queries on Neo4j
- Human-readable summarization of query results
- Data import pipeline for building Neo4j graph data
- Full-stack setup with backend API and frontend UI

## 🧠 System Workflow
1. User inputs a natural language question
2. LLM converts the question into a Cypher query
3. Cypher query is executed on Neo4j
4. Query results are transformed into natural language responses
5. Results are displayed to the user via the frontend

## 🛠 Tech Stack
**Backend**
- Python
- Flask
- LangChain
- Neo4j
- py2neo
- OpenAI-compatible LLM APIs

**Frontend**
- Vue.js
- JavaScript / HTML / CSS


## ▶️ How to Run Locally

### 1. Start Neo4j
Make sure Neo4j is running locally or remotely, and note the following:
- Neo4j URI
- Username
- Password

### 2. Run Backend
```bash
cd backend
pip install -r requirements.txt
python import_data_to_neo4j.py
python app.py
```

### 3. Run Frontend
```bash
cd FrontEnd
npm install
npm run serve
```
