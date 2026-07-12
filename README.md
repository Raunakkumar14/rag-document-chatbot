# RAG Question Answering System

A terminal-based Retrieval-Augmented Generation (RAG) application that enables users to ask questions about their documents. The system retrieves the most relevant document chunks using ChromaDB and MMR retrieval, then generates accurate, context-aware responses using Google's Gemini 2.5 Flash.

## Features

* Load PDF documents
* Split documents into manageable text chunks
* Generate embeddings using Mistral Embeddings
* Store embeddings in Chroma Vector Database
* Retrieve relevant document chunks using MMR (Maximum Marginal Relevance)
* Generate context-aware answers with Gemini 2.5 Flash
* Terminal-based interactive question-answering interface
* Prevents hallucinations by answering only from the provided document context

## Tech Stack

* Python
* LangChain
* ChromaDB
* Mistral Embeddings
* Google Gemini 2.5 Flash
* PyPDF
* Python Dotenv

## Project Workflow

```text
PDF Document
      │
      ▼
Document Loader
      │
      ▼
Text Chunking
      │
      ▼
Mistral Embeddings
      │
      ▼
Chroma Vector Database
      │
      ▼
MMR Retriever
      │
      ▼
Prompt Template
      │
      ▼
Gemini 2.5 Flash
      │
      ▼
Generated Answer
```

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
```

Move into the project directory:

```bash
cd YOUR_REPOSITORY
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file in the project root and add:

```env
MISTRAL_API_KEY=your_mistral_api_key
GOOGLE_API_KEY=your_google_api_key
```

## Usage

### Step 1

Run the document ingestion script to create the vector database.

```bash
python ingest.py
```

### Step 2

Start the RAG application.

```bash
python rag.py
```

### Step 3

Ask questions about your document directly from the terminal.

Example:

```text
You : What skills are mentioned in the resume?

AI : The resume mentions Python, FastAPI, SQL, and Machine Learning.
```

Type `0` to exit the application.


## Future Improvements

* Streamlit or Gradio web interface
* Multi-document support
* Chat history
* Source citations
* Metadata filtering
* Hybrid Search
* Reranking
* Agentic RAG

## Author

Raunak kumar
