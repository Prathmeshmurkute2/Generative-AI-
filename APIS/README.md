# SPPU AI Syllabus Assistant

An AI-powered chatbot that helps students interact with SPPU syllabus PDFs using Retrieval-Augmented Generation (RAG).

Instead of manually searching through large syllabus PDFs, students can ask questions in natural language and get relevant answers instantly.

---

## Features

* Load and process SPPU syllabus PDFs
* Semantic search using FAISS vector database
* HuggingFace sentence-transformer embeddings
* Gemini-powered answer generation
* Retrieval-Augmented Generation (RAG) pipeline
* Interactive command-line chatbot

---

## Tech Stack

* Python
* LangChain
* Google Gemini API
* FAISS
* HuggingFace Embeddings
* PyPDF
* Sentence Transformers

---

## Project Architecture

```text
PDF
 ↓
Document Loader
 ↓
Text Chunking
 ↓
Embeddings Generation
 ↓
FAISS Vector Store
 ↓
Retriever
 ↓
Gemini LLM
 ↓
Final Response
```

---

## Installation

### 1. Clone Repository

```bash
git clone https://github.com/your-username/sppu-ai-syllabus-assistant.git

cd sppu-ai-syllabus-assistant
```

---

### 2. Create Virtual Environment

```bash
uv venv
```

Activate environment:

### Windows

```bash
.venv\Scripts\activate
```

---

### 3. Install Dependencies

```bash
uv pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the root directory:

```env
GOOGLE_API_KEY=your_api_key_here
```

Get Gemini API key from:

https://aistudio.google.com/

---

## Run the Application

```bash
python app.py
```

---

## Example Questions

* What are the subjects in semester 4?
* What are the topics in Unit III of Data Science?
* How many practicals are there?
* What is the syllabus of DBMS?

---

## Current Features

* PDF ingestion
* Text chunking
* Semantic retrieval
* Vector search
* Gemini integration
* Interactive Q&A

---

## Future Improvements

* Streamlit/React frontend
* Chat memory
* Multi-PDF support
* Subject-wise filtering
* Previous year question paper support
* Study roadmap generation
* Voice assistant integration

---

## Learning Outcomes

This project helped in understanding:

* Retrieval-Augmented Generation (RAG)
* Vector databases
* Embeddings
* Prompt engineering
* Semantic search
* LangChain workflows
* LLM integration

---

## Author

Prathmesh Murkute

Artificial Intelligence & Data Science Student
Savitribai Phule Pune University
