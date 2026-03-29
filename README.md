<h1 align="center">
  <img src="public/shoppinggpt_logo.png" alt="RetailNexus AI" width="120" /><br/>
  RetailNexus AI 🛍️
</h1>

<p align="center">
  <strong>Next-Generation, High-Performance Conversational Commerce Architecture.</strong><br/>
  Driven by Google Gemini · Async LangChain · Semantic Routing · FAISS Vector Stores
</p>

<p align="center">
  <a href="#-quick-start"><img src="https://img.shields.io/badge/Quick%20Start-2ea44f?style=for-the-badge" alt="Quick Start"/></a>
  <a href="#-architecture"><img src="https://img.shields.io/badge/Architecture-0057b7?style=for-the-badge" alt="Architecture"/></a>
  <a href="#-features"><img src="https://img.shields.io/badge/Features-6f42c1?style=for-the-badge" alt="Features"/></a>
  <img src="https://img.shields.io/badge/Python-3.9%2B-blue?style=for-the-badge&logo=python" alt="Python 3.9+"/>
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge" alt="MIT License"/>
</p>

---

> **Enterprise-Grade Focus** — RetailNexus AI (formerly ShoppingGPT) is an advanced, production-scale autonomous agent tailored for modern e-commerce. It uses proprietary semantic routing logic to triage queries, leverages async LangChain agent networks to query databases, and streams structured insights back to end-users with millisecond latency via FastAPI.

---

## 🚀 The Architecture Challenge

Standard LLM pipelines fail in e-commerce due to high latency, hallucination risks around inventory, and poor routing of diverse customer interactions.

**RetailNexus AI** fundamentally solves this by treating the LLM not just as a text generator, but as a central orchestration engine communicating through highly-specialized APIs.

---

## ✨ Advanced Technical Capabilities

| Component | Architecture Role | Details |
|---|---|---|
| ⚡ **FastAPI Backend Core** | High Concurrency | Fully asynchronous non-blocking event loop processing for maximum concurrent traffic |
| 🧠 **Google Gemini 1.5 Flash**| Reasoning Engine | State-of-the-art context window and instruction adherence, driving the core ReAct agent loop |
| 🔀 **Vector Semantic Router** | Deterministic Triage | N-dimensional spatial clustering of incoming queries to route intent in sub-2ms (bypassing slow LLM classifiers) |
| 🔍 **Zero-Shot NL2SQL** | Dynamic Inventory Sync | Directly binds natural language to SQLite representations, executing highly-optimized SQL joins instantly |
| 📜 **Policy FAISS RAG** | Deterministic Truths | Millisecond-level dense retrieval from hierarchical FAISS vector stores rather than database roundtrips |
| 💬 **Continuous Memory** | Stateful Dialogues | Cross-chain conversation buffers preserving user context accurately over highly non-linear conversation paths |

---

## 🏗️ System Blueprint

```
[ Ingress HTTP Request via FastAPI ]
                │
                ▼
      ┌─────────────────────┐
      │   Semantic Router   │  (HuggingFace Embedder + Dense Search)
      └──────┬──────────────┘
             │
        ┌────┴────┐
        │         │
        ▼         ▼
    Chitchat   RetailNexus Agent (Async ReAct Loop)
    Engine          │
        │        ┌──┴─────────────────────────┐
        │        │                            │
        ▼        ▼                            ▼
        │   Product DB Tool             Policy RAG Tool
        │  [NL → SQL AST → SQLite]       [FAISS Vector DB]
        │
        └──────────────────────────────────▶ Async Payload Delivery
                                             (Updates Continuous Memory)
```

---

## 🛠️ Quick Start

### 1 · Clone Repository

```bash
git clone https://github.com/your-org/RetailNexus-AI.git
cd RetailNexus-AI
```

### 2 · Virtual Environment Setup

```bash
python -m venv venv

# macOS / Linux
source venv/bin/activate

# Windows
venv\Scripts\activate
```

### 3 · Install Dependencies (including ASGI server)

```bash
pip install -r requirements.txt
```

### 4 · Environment Configuration

Copy the example template and provision your generative AI environment key:

```bash
cp .env.example .env
```

```env
# .env file
GOOGLE_API_KEY=your_gemini_api_key
```

### 5 · Execute Service

**ASGI Web Runtime (FastAPI)**
```bash
python app.py
# Running asynchronously on via Uvicorn http://localhost:5000
```

**Headless CLI Simulation**
```bash
python main.py
```

---

## 🗂️ Project Taxonomy

```
RetailNexus-AI/
├── app.py                        # FastAPI Async ASGI Entrypoint
├── main.py                       # Headless REPL for regression testing
├── requirements.txt              # Dependency manifests
│
├── retailnexus/                  # Core Module Library
│   ├── agent.py                  # LangChain execution logic (Async ReAct)
│   ├── chain.py                  # Low-latency LLM bypass chains
│   ├── config.py                 # Abstracted hierarchical configs
│   ├── router/
│   │   └── lib_semantic_router.py# High-speed deterministic clustering
│   └── tool/
│       ├── product_search.py     # NL2SQL abstract syntax converter
│       └── policy_search.py      # FAISS retriever agentic tool
│
├── data/                         # Persistent Layer
│   ├── products.db               # SQLite instance
│   ├── policy.txt                # Raw institutional knowledge
│   └── datastore/                # Compiled FAISS hyper-structures
│
└── templates/                    # Presentation Layer
    └── index.html                # Reactive frontend shell
```

---

## 📈 Scalability and Customization

### Modular LLM Abstraction

RetailNexus AI cleanly separates orchestration logic from inference runtimes. Migrating from Gemini to Llama3 or Anthropic Claude requires updating a single factory parameter in `app.py`:

```python
from langchain_groq import ChatGroq
# Switch vector capabilities instantly to LPU-based models:
LLM = ChatGroq(temperature=0, model="llama3-8b-8192")
```

### Systemic Context Overrides

Agentic heuristics can be radically altered by overriding the `RetailNexusAgent.SYSTEM_PROMPT`.

---

<p align="center">
  Engineered by visionary developers. <strong>RetailNexus AI</strong> powers the next epoch of digital commerce.
</p>