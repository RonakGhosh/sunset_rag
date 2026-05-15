# 🌇 SUnsET RAG

> Research-Oriented Conversational RAG System implementing concepts from the EMNLP 2025 paper:

# 📄 “Unstructured Evidence Attribution for Long Context Query Focused Summarization”

This project is a practical implementation and extension of the research ideas proposed in the paper, focused on:

- Evidence-grounded summarization
- Citation attribution
- Long-context retrieval
- Query-focused summarization
- Reliable factual grounding using RAG

The system transforms those research concepts into a full real-world AI application using:

- Groq LLMs
- Hybrid Retrieval
- FAISS
- BM25
- Cross-Encoder Reranking
- Multi-PDF Retrieval
- Streaming Responses
- Interactive Citation UI

---

# 🧠 Research Motivation

Large Language Models often hallucinate facts when summarizing long documents.

The paper proposes:
- retrieving supporting evidence
- grounding summaries in source passages
- providing attribution for generated claims

This project implements those ideas using a production-style Retrieval-Augmented Generation (RAG) pipeline.

---

# 🚀 Key Features

## ✅ Evidence-Grounded Summarization
Generated responses are grounded in retrieved evidence chunks from PDFs.

---

## ✅ Citation Attribution System
Every factual statement includes citations mapped to retrieved evidence passages.

Example:

```text
IP fragmentation occurs when packets exceed MTU [2]
```

---

## ✅ Conversational RAG
Supports multi-turn conversations with contextual memory.

---

## ✅ Query Rewriting
Follow-up questions are rewritten into standalone retrieval-friendly queries.

Example:

```text
User: What is MTU?
User: Why is it important?
```

becomes:

```text
Why is MTU important in networking?
```

---

## ✅ Hybrid Retrieval
Combines:
- Dense semantic retrieval (FAISS embeddings)
- Sparse lexical retrieval (BM25)

for improved evidence recall.

---

## ✅ Cross-Encoder Reranking
Retrieved chunks are reranked using a transformer-based cross encoder for higher relevance precision.

---

## ✅ Multi-PDF Support
Supports retrieval across multiple uploaded documents simultaneously.

---

## ✅ Streaming Responses
Groq token streaming enables real-time answer generation.

---

## ✅ Interactive Citation UI
- Clickable citations
- Evidence cards
- Query term highlighting
- Source-grounded explanations

---

# 🏗️ System Architecture

```text
User Query
    ↓
Conversation Memory
    ↓
Query Rewriting
    ↓
Hybrid Retrieval
    ├── FAISS Semantic Search
    └── BM25 Lexical Search
    ↓
Cross-Encoder Reranking
    ↓
Prompt Construction
    ↓
Groq LLM Generation
    ↓
Citation Mapping
    ↓
Interactive Streamlit UI
```

---

# 📂 Project Structure

```text
SUNSET_RAG/
│
├── backend/
│   ├── bm25_retriever.py
│   ├── chunking.py
│   ├── citation_utils.py
│   ├── generation_pipeline.py
│   ├── groq_client.py
│   ├── highlight_utils.py
│   ├── html_utils.py
│   ├── output_parser.py
│   ├── prompts.py
│   ├── query_rewriter.py
│   ├── rag_pipeline.py
│   └── reranker.py
│
├── frontend/
│   └── app.py
│
├── utils/
│   ├── embeddings.py
│   └── pdf_loader.py
│
├── vectorstore/
├── uploads/
├── data/
├── requirements.txt
├── .env
└── README.md
```

---

# ⚙️ Tech Stack

| Component | Technology |
|---|---|
| LLM Inference | Groq |
| Frontend | Streamlit |
| Vector Database | FAISS |
| Embeddings | Sentence Transformers |
| Lexical Retrieval | BM25 |
| Reranking | Cross Encoder |
| PDF Processing | PyPDF |
| Framework | LangChain |

---

# 🔑 Environment Variables

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
HF_TOKEN=your_huggingface_token
```

---

# ▶️ Installation

## 1️⃣ Clone Repository

```bash
git clone https://github.com/RonakGhosh/sunset_rag.git
cd sunset_rag
```

---

## 2️⃣ Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / Mac

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

# ▶️ Run Application

```bash
streamlit run frontend/app.py
```

---

# ☁️ Streamlit Cloud Deployment

Add secrets:

```toml
GROQ_API_KEY = "your_key"
HF_TOKEN = "your_key"
```

inside:

```text
.streamlit/secrets.toml
```

---

# 🔍 Retrieval Pipeline

## 1. Semantic Retrieval
Dense vector retrieval using:
- FAISS
- all-MiniLM-L6-v2 embeddings

---

## 2. BM25 Retrieval
Lexical keyword retrieval for factual matching.

---

## 3. Hybrid Retrieval
Combines semantic and lexical search results.

---

## 4. Cross-Encoder Reranking
Uses:
```text
cross-encoder/ms-marco-MiniLM-L-6-v2
```

to rerank retrieved chunks based on query relevance.

---

# 📚 Citation Attribution Pipeline

The model:
1. Retrieves evidence
2. Generates grounded responses
3. Detects citations
4. Maps citations to source chunks
5. Displays interactive evidence cards

This closely follows the evidence attribution ideas proposed in the paper.

---

# 🎨 Frontend Features

- Modern dark UI
- Streaming responses
- Multi-PDF upload
- Citation navigation
- Evidence highlighting
- Chat history
- Interactive evidence cards

---

# 📄 Example Use Cases

- Research paper summarization
- Academic Q&A
- Technical document analysis
- Evidence-grounded AI assistants
- Conversational document intelligence

---

# 🚀 Future Improvements

- Parent document retrieval
- Agentic RAG
- Citation verification
- Hallucination detection
- Evaluation dashboards
- PDF page rendering
- Knowledge graph integration

---

# 👨‍💻 Author

Ronak Ghosh

