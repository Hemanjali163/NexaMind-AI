
# 🧠 NexaMind AI

### Intelligent Enterprise Knowledge Assistant Using LLMs, RAG and Agentic AI

## 📌 Project Overview

NexaMind AI is an intelligent enterprise knowledge assistant that enables employees to retrieve, summarize and compare information from organizational documents using natural language.

The system combines Large Language Models (LLMs), Retrieval-Augmented Generation (RAG), vector databases and agentic workflows to provide context-aware responses with source citations.

## ✨ Key Features

- AI-powered enterprise question answering
- Retrieval-Augmented Generation (RAG)
- Agentic workflows using LangGraph
- Document summarization and comparison
- Conversational memory and follow-up questions
- PDF, DOCX and TXT document processing
- Semantic search using vector embeddings
- Source document citations
- Handling of questions with unavailable information
- User registration and authentication
- JWT-based authentication
- Role-based access control
- Admin dashboard for document management
- Interactive Streamlit chat interface
- REST APIs using FastAPI
- Automated testing and code coverage reporting

## 🛠️ Technology Stack

| Category | Technology |
|---|---|
| Programming Language | Python 3.12 |
| Large Language Model | Google Gemini |
| LLM Framework | LangChain |
| Agentic AI | LangGraph |
| Embedding Model | all-MiniLM-L6-v2 |
| Vector Database | ChromaDB |
| Backend | FastAPI |
| Frontend | Streamlit |
| Database | SQLite |
| Authentication | JWT |
| Document Processing | PyPDF, python-docx |
| Testing | Pytest, HTTPX, pytest-cov |
| Version Control | Git and GitHub |

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[Admin / Employee] --> B[Streamlit Interface]
    B --> C[FastAPI Backend]
    C --> D[Authentication and Authorization]
    D --> E[LangGraph Agent Router]
    E --> F[Question Agent]
    E --> G[Summary Agent]
    E --> H[Comparison Agent]
    F --> I[RAG Pipeline]
    G --> I
    H --> I
    I --> J[ChromaDB Vector Database]
    I --> K[Google Gemini LLM]
    I <--> L[Conversational Memory]
    K --> M[Answer and Source Citations]
    M --> B
    N[Admin Document Upload] --> O[Document Processing]
    O --> P[Text Chunking]
    P --> Q[Vector Embeddings]
    Q --> J
    D --> R[SQLite Database]
```

## 🤖 Agentic AI Workflow

NexaMind AI uses three specialized agents:

- **Question Agent:** Answers document-based questions.
- **Summary Agent:** Generates structured summaries from retrieved content.
- **Comparison Agent:** Compares policies and information from documents.

The LangGraph router selects the appropriate agent based on the user's intent.

## 📂 Project Structure

```text
NexaMind-AI/
├── backend/
│   ├── __init__.py
│   ├── agents.py
│   ├── auth.py
│   ├── document_processor.py
│   ├── embeddings.py
│   ├── main.py
│   ├── memory.py
│   ├── rag_pipeline.py
│   └── security.py
├── frontend/
│   └── app.py
├── tests/
│   ├── test_api.py
│   ├── test_document_processor.py
│   └── test_rag.py
├── data/
├── vector_db/
├── chat.py
├── create_admin.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 🚀 Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Hemanjali163/NexaMind-AI.git
cd NexaMind-AI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root and configure the required Gemini API key, model and authentication settings.

Never commit actual API keys or authentication secrets to GitHub.

### 6. Create an administrator account

```bash
python create_admin.py
```

### 7. Start the FastAPI backend

```bash
python -m uvicorn backend.main:app --reload
```

API documentation:

http://localhost:8000/docs

### 8. Start the Streamlit frontend

Open another terminal, activate the virtual environment and run:

```bash
python -m streamlit run frontend/app.py
```

Application URL:

http://localhost:8501

### 9. Upload documents

Log in as an administrator and upload sample organizational documents through the Admin Dashboard before asking document-based questions.

## 💬 Example Questions

- How many paid leaves do employees get?
- Can I carry them forward?
- Summarize the employee benefits.
- Compare paid leaves and sick leaves.
- When can employees replace their company laptops?
- When should employees report lost devices?

## 🔐 User Roles

### Administrator

- Access the AI assistant
- Access the admin dashboard
- Upload organizational documents

### Employee

- Access the AI assistant
- Ask document-based questions
- Summarize and compare policies
- View source citations

## 🧪 Testing and Evaluation

The project includes automated tests for API endpoints, document processing, retrieval, agent routing and conversational memory.

| Metric | Result |
|---|---|
| Total Test Cases | 18 |
| Passed Test Cases | 18 |
| Failed Test Cases | 0 |
| Test Pass Rate | 100% |
| Backend Code Coverage | 70% |
| Agent Module Coverage | 98% |
| Document Processing Coverage | 97% |
| RAG Pipeline Coverage | 93% |

Run all tests:

```bash
python -m pytest tests/ -v
```

Generate a coverage report:

```bash
python -m pytest tests/ -v --cov=backend --cov-report=term-missing --cov-report=html
```

These results represent the current test suite and do not guarantee complete answer accuracy or production security.

## 📸 Application Screenshots

Application screenshots will be added here.

## 🔮 Future Enhancements

- Cloud deployment
- Advanced document retrieval and reranking
- Improved citation verification
- Multilingual document support
- Voice-based interaction
- Advanced analytics dashboard
- Enterprise single sign-on
- Docker-based deployment
- Expanded security and integration testing

## 👩‍💻 Developer

**Hemanjali Challa**

B.Tech – SRM Institute of Science and Technology

GitHub: https://github.com/Hemanjali163

---

NexaMind AI — Making enterprise knowledge accessible through intelligent AI.
---

## 📸 Application Screenshots

### 1. Login Page
![Login Page](screenshots/login.png)

### 2. User Registration
![Registration Page](screenshots/registration.png)

### 3. AI Knowledge Assistant
![AI Assistant](screenshots/ai_assistant.png)

### 4. Conversational Memory
![Conversation Memory](screenshots/conversation_memory.png)

### 5. Document Summarization Agent
![Summary Agent](screenshots/summary_agent.png)

### 6. Document Comparison Agent
![Comparison Agent](screenshots/comparison_agent.png)

### 7. Admin Dashboard
![Admin Dashboard](screenshots/admin_dashboard.png)

### 8. Document Upload
![Document Upload](screenshots/document_upload.png)

### 9. FastAPI Swagger Documentation
![API Documentation](screenshots/api_docs.png)

### 10. Automated Testing and Code Coverage
![Test Coverage](screenshots/test_coverage.png)

**Testing Results:**
- 18 automated tests passed
- 70% backend code coverage

---