# 📄 Intelligent Pre-Submission Paper Review System (RAG-Based)

## 🚀 Overview

This project implements an intelligent system that analyzes research papers before submission and provides structured feedback. It uses a lightweight Retrieval-Augmented Generation (RAG) pipeline to identify issues in clarity, methodology, and completeness, helping authors improve their work before peer review.

---

## 🎯 Features

* 📄 Upload research paper (PDF)
* 🧠 Extract and process document text
* 🔍 Retrieve relevant content using TF-IDF (lightweight RAG)
* 🤖 Automated review generation (rule-based / LLM optional)
* 📊 Structured feedback:

  * Clarity issues
  * Methodology gaps
  * Missing components
  * Suggestions for improvement

---

## 🏗️ System Architecture

```
PDF Upload
   ↓
Text Extraction (PyMuPDF)
   ↓
Chunking
   ↓
TF-IDF Retrieval
   ↓
Reviewer Module
   ↓
Structured Feedback Output
```

---

## ⚙️ Tech Stack

### Backend

* FastAPI
* PyMuPDF (PDF parsing)
* Scikit-learn (TF-IDF retrieval)

### Frontend

* HTML + JavaScript (simple UI)

### Optional (LLM Integration)

* OpenAI API
* Gemini API
* Ollama (local LLM)

---

## 📂 Project Structure

```
paper-reviewer/
│
├── backend/
│   ├── main.py
│   ├── rag.py
│   ├── pdf_parser.py
│   ├── requirements.txt
│
├── frontend/
│   └── index.html
```

---

## 🛠️ Installation & Setup

### 1. Clone Repository

```
git clone <your-repo-link>
cd paper-reviewer
```

---

### 2. Setup Backend

```
cd backend
python -m venv venv
venv\Scripts\activate   # Windows
pip install -r requirements.txt
```

---

### 3. Run Server

```
uvicorn main:app --reload
```

Server runs at:

```
http://127.0.0.1:8000
```

---

### 4. Run Frontend

Open:

```
frontend/index.html
```

in your browser.

---

## 📌 API Endpoint

### POST `/review/`

#### Input:

* PDF file (multipart/form-data)

#### Output:

```json
{
  "review": "Generated feedback..."
}
```

---

## 🧠 How It Works

1. Extracts text from uploaded PDF
2. Splits into chunks
3. Uses TF-IDF to retrieve relevant sections
4. Passes context to reviewer module
5. Generates structured feedback

---

## ⚡ Sample Output

```
Issues Found:
- Missing evaluation metrics (accuracy/F1-score)
- Dataset description is incomplete
- No baseline comparison provided

Suggestions:
- Add quantitative results
- Compare with existing methods
- Improve clarity in methodology section
```

---

## 🧪 Evaluation Strategy

* Compare system feedback with human reviewers
* Measure usefulness of suggestions
* Evaluate detection of missing components

---

## ⚠️ Limitations

* Rule-based reviewer lacks deep semantic understanding
* PDF parsing may fail for scanned documents
* No true novelty detection (yet)

---

## 🚀 Future Improvements

* Section-wise analysis (Abstract, Methodology, etc.)
* Multi-reviewer simulation
* Integration with academic databases (arXiv, Semantic Scholar)
* LLM-based scoring system
* UI improvements (React dashboard)

---

## 💡 Key Design Decision

The system uses a **hybrid approach**:

* Lightweight TF-IDF retrieval for speed
* Modular reviewer (rule-based / LLM)

This ensures:

* Low resource usage
* Robustness without API dependency
* Easy extensibility

---

## 👨‍💻 Author

Akshit Jain

---

## ⭐ Notes

This project is designed as a fast, deployable MVP demonstrating the application of RAG techniques in academic paper review systems.
