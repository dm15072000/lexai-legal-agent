# ⚖️ LexAI — Legal Intelligence Agent

> An AI-powered legal research assistant built with **smolagents**, **Groq (LLaMA 3.3 70B)**, and **FastAPI**.

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=flat-square&logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115-009688?style=flat-square&logo=fastapi)
![smolagents](https://img.shields.io/badge/smolagents-1.9-yellow?style=flat-square)
![Groq](https://img.shields.io/badge/Groq-LLaMA_3.3_70B-orange?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

---

## 🔍 What It Does

LexAI is a full-stack AI agent that answers legal questions using a suite of specialized tools and live web search:

| Tool | Description |
|------|-------------|
| 📖 `get_legal_definition` | Instantly defines 12+ core legal terms |
| ⚖️ `classify_case_type` | Identifies the branch of law for any situation |
| 🌍 `get_jurisdiction_info` | Explains legal systems across 8 countries |
| 📄 `LegalDocumentDraftTool` | Generates NDA, contracts, demand letters |
| 🔎 `DuckDuckGoSearchTool` | Live search for case law and legal news |
| 🌐 `VisitWebpageTool` | Reads full articles from legal sources |

---

## 🏗️ Architecture

```
lexai/
├── main.py                    # FastAPI server + API routes
├── backend/
│   └── agent.py               # smolagents agent + all tools
├── frontend/
│   ├── templates/
│   │   └── index.html         # Chat UI (vanilla JS + CSS)
│   └── static/
├── requirements.txt
├── .env.example
└── README.md
```

**Stack:**
- **LLM:** Groq API — LLaMA 3.3 70B (free tier, blazing fast)
- **Agent Framework:** [smolagents](https://github.com/huggingface/smolagents) by HuggingFace
- **Backend:** FastAPI + Uvicorn
- **Frontend:** Vanilla HTML/CSS/JS (no frameworks, no build step)

---

## 🚀 Getting Started

### 1. Clone the repo
```bash
git clone https://github.com/dm15072000/lexai.git
cd lexai
```

### 2. Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up your API key
```bash
cp .env.example .env
# Edit .env and add your Groq API key
# Get a free key at: https://console.groq.com
```

### 5. Run the app
```bash
python main.py
```

Then open [http://localhost:8000](http://localhost:8000) in your browser.

---

## 💬 Example Queries

- *"What is the legal definition of habeas corpus?"*
- *"My landlord won't return my security deposit — what are my options?"*
- *"Draft me an NDA template for a new business partnership"*
- *"I was fired after reporting workplace harassment. What type of law applies in the USA?"*
- *"Compare the legal systems of Germany and the UK"*
- *"Search for recent Supreme Court rulings on digital privacy rights"*

---

## ⚠️ Disclaimer

LexAI provides **general legal information only**. It is not a licensed attorney and cannot provide legal advice. Always consult a qualified legal professional for your specific situation.

---

## 📄 License

MIT License — free to use, modify, and distribute.

---

## 🙌 Built With

- [smolagents](https://github.com/huggingface/smolagents) — HuggingFace agent framework
- [Groq](https://groq.com) — ultra-fast LLM inference
- [FastAPI](https://fastapi.tiangolo.com) — modern Python web framework
- [LiteLLM](https://github.com/BerriAI/litellm) — unified LLM API interface
