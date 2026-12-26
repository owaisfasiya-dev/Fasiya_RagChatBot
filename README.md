# Fasiya_RagChatBot
# AI-Powered Telecom Customer Support Chatbot

An intelligent Telecom Customer Support Chatbot built using **Retrieval-Augmented Generation (RAG)** to provide accurate, context-aware responses to customer queries using FAQs, resolved support tickets, and PDF user guides.

## Project Overview

This project implements a RAG-based chatbot that retrieves relevant information from multiple knowledge sources and uses a Large Language Model (LLM) to generate helpful customer support responses.

The application combines semantic search, vector databases, and Generative AI to improve the customer support experience.

## Architecture

Customer Query → Streamlit Interface → Merged Retriever → ChromaDB → Retrieved Context → Groq LLM → Generated Response

## Key Features

- **Multi-Source Retrieval:** Retrieves information from FAQ entries, resolved support tickets, and PDF user guides.
- **Semantic Search:** Uses Hugging Face Sentence Transformer embeddings.
- **Vector Database:** Stores and searches document embeddings using ChromaDB.
- **RAG Pipeline:** Combines retrieved context with customer queries to generate relevant answers.
- **LLM Integration:** Uses Groq API for language model inference.
- **Interactive UI:** Provides a user-friendly chatbot interface using Streamlit.
- **Context-Based Responses:** Restricts answers to retrieved knowledge and provides fallback guidance when information is unavailable.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| LangChain | RAG pipeline orchestration |
| Groq | LLM inference |
| ChromaDB | Vector storage |
| Hugging Face | Text embeddings |
| Sentence Transformers | Semantic representation |
| Streamlit | Chatbot interface |
| PyPDF | PDF document processing |

## Knowledge Sources

1. FAQs – General telecom policies and troubleshooting information.
2. Support Tickets – Previously resolved customer issues and solutions.
3. PDF Guides – Technical documentation split into searchable chunks.

## Project Structure

```text
fasiya_ragchatbot/
│
├── Fasiyaragchatbot.py
├── rag_chain.py
├── retriever.py
├── requirements.txt
├── chroma_store/
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd fasiya_ragchatbot
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API Key

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
```

Never commit your API key to GitHub.

### 5. Run the application

```bash
streamlit run Fasiyaragchatbot.py
```

## Deployment

The application can be deployed using Streamlit Community Cloud by connecting the GitHub repository and configuring the required API secrets.

## Learning Outcomes

- Hands-on implementation of Retrieval-Augmented Generation.
- Building multi-source document retrieval pipelines.
- Working with vector databases and semantic search.
- Integrating LLMs into real-world applications.
- Developing and deploying AI-powered applications using Python.

## Author

**Fasiya Owais**

Data Engineer | Python | SQL | Informatica | Generative AI | RAG
