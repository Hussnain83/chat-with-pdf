# 📚 Chat with PDF

An AI-powered chatbot that lets you upload PDF documents and interact with them intelligently — ask questions, generate summaries, get MCQs, and take interactive quizzes, all through a clean browser-based interface.

---

## ✨ Features

| Feature | Description |
|---|---|
| 💬 **Conversational Q&A** | Ask natural language questions and get answers grounded in your PDF content via RAG |
| 📄 **Summarization** | Generate a concise 1–2 paragraph summary of your uploaded documents instantly |
| ❓ **MCQ Generation** | Auto-generate 5 formatted multiple choice questions with correct answers highlighted |
| 🧪 **Interactive Quiz Mode** | Take a scored, interactive quiz with instant feedback and explanations per question |
| ⚡ **Semantic Search** | FAISS vector store + Gemini embeddings for fast, context-aware retrieval |
| 🔑 **Bring Your Own Key** | Enter your Gemini API key directly in the sidebar — no hardcoding needed |

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| LLM | Google Gemini 2.5 Flash (`gemini-2.5-flash`) |
| Embeddings | `models/gemini-embedding-001` |
| Framework | LangChain (LCEL) |
| UI | Streamlit |
| PDF Parsing | PyPDF2 |
| Vector Store | FAISS (CPU) |
| Language | Python 3.9+ |

---

## 📁 Project Structure

```
chat-with-pdf/
├── src/
│   ├── app.py              # Main Streamlit app & UI logic
│   ├── pdf_utils.py        # PDF text extraction & chunking
│   ├── vector_store.py     # FAISS vector store creation
│   ├── rag_chain.py        # RAG chain for Q&A
│   ├── summary.py          # Summarization chain
│   ├── mcq.py              # MCQ generation chain
│   ├── quiz_mode.py        # Interactive quiz chain & parser
│   └── htmlTempletes.py    # Custom chat bubble HTML/CSS
├── .gitignore
├── requirements.txt
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.9+
- A Google Gemini API key — [Get one here](https://aistudio.google.com/app/apikey)

### Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/Hussnain83/chat-with-pdf.git
   cd chat-with-pdf
   ```

2. **Create and activate a virtual environment**

   ```bash
   python -m venv venv

   # Windows
   venv\Scripts\activate

   # macOS / Linux
   source venv/bin/activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **(Optional) Set up a `.env` file** for your API key

   ```env
   GEMINI_API_KEY=your_gemini_api_key_here
   ```

   > If you skip this, you can enter the key directly in the sidebar when the app runs.

### Run the App

```bash
streamlit run src/app.py
```

Open your browser at `http://localhost:8501`.

---

## 🖥️ Usage

1. **Enter your Gemini API key** in the sidebar (or set it via `.env`)
2. **Upload one or more PDFs** using the sidebar file uploader
3. Click **Process** — the app will extract, chunk, embed, and index your documents
4. Choose what you want to do:
   - 💬 Type a question in the chat input for **Q&A**
   - 📄 Click **Summary** to get an instant document overview
   - ❓ Click **Generate MCQs** in the sidebar for formatted questions + answers
   - 🧪 Click **Start Quiz Mode** for a scored interactive quiz
5. Click **Clear Conversation** to reset the chat history

---

## ⚙️ Environment Variables

| Variable | Description |
|---|---|
| `GEMINI_API_KEY` | Your Google Gemini API key (optional if entered via UI) |

---

## 📦 Key Dependencies

```
streamlit
langchain >= 0.2.0
langchain-google-genai >= 0.1.4
langchain-community >= 0.2.0
langchain-text-splitters >= 0.2.0
faiss-cpu
PyPDF2
python-dotenv
```

Full list in [`requirements.txt`](requirements.txt).

---

## 🤝 Contributing

Contributions are welcome! Feel free to open an issue or submit a pull request.

---

## 📄 License

This project is open source.
