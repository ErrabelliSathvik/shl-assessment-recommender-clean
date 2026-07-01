# SHL Assessment Recommendation Chatbot

## Overview

This project is a FastAPI-based chatbot that recommends SHL assessments using Retrieval-Augmented Generation (RAG).

## Features

- Recommends SHL assessments
- Semantic search using FAISS
- Gemini 2.5 Flash integration
- FastAPI REST API
- Conversation support
- Swagger API documentation

## Tech Stack

- Python
- FastAPI
- Sentence Transformers
- FAISS
- Google Gemini
- Uvicorn

## Installation

```bash
pip install -r requirements.txt
```

Run

```bash
uvicorn app:app --reload
```

## Endpoints

### Health

```
GET /health
```

Returns

```json
{
  "status": "ok"
}
```

### Chat

```
POST /chat
```

Example

```json
{
  "messages": [
    {
      "role": "user",
      "content": "Need Java assessment for hiring freshers."
    }
  ]
}
```

## Project Structure

```
app.py
llm.py
retriever.py
embed.py
scraper.py
catalog.json
documents.pkl
faiss.index
requirements.txt
README.md
```