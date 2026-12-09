# PDF-Based RAG Chatbot

A Retrieval-Augmented Generation (RAG) chatbot that allows users to upload PDF documents and ask questions based on their content. It uses OpenAI embeddings, FAISS vector storage and GPT-4o mini to retrieve relevant information and generate context-based answers.

## 🚀 Project Overview

Reading and searching through large PDF documents can be time-consuming. This project simplifies the process by allowing users to upload a PDF and interact with its content through a chatbot.

The application follows the RAG architecture to retrieve relevant information from uploaded documents and generate meaningful answers using an LLM.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Streamlit | User interface |
| pdfplumber | PDF text extraction |
| LangChain | Connecting RAG components |
| OpenAI Embeddings | Text-to-vector conversion |
| FAISS | Vector storage and similarity search |
| GPT-4o mini | Answer generation |

## 🏗️ Project Architecture

The project consists of two main workflows:

### 1. Document Ingestion

1. **PDF Upload:** Users upload PDF documents through the Streamlit interface.
2. **Text Extraction:** pdfplumber extracts text from all PDF pages.
3. **Text Chunking:** LangChain's `RecursiveCharacterTextSplitter` divides large text into smaller chunks.
4. **Embedding Generation:** OpenAI's `text-embedding-3-small` model converts text chunks into numerical vectors.
5. **Vector Storage:** FAISS stores the generated embeddings for efficient similarity search.

### 2. Question and Answer Generation

1. **User Input:** Users enter questions through the Streamlit interface.
2. **Question Embedding:** The same OpenAI embedding model converts the question into a vector.
3. **Similarity Search:** The retriever searches FAISS using Maximum Marginal Relevance (MMR).
4. **Relevant Document Retrieval:** The system retrieves the most relevant document chunks.
5. **Context Formatting:** Retrieved chunks are combined into a single context.
6. **Prompt Engineering:** Instructions guide the LLM to answer using only the provided document context.
7. **Answer Generation:** GPT-4o mini generates the final response.
8. **Output Parsing:** The output parser extracts the final text and Streamlit displays it to the user.

### Architecture Flow

```text
             PDF DOCUMENT
                   |
                   v
             PDF Upload
                   |
                   v
            Text Extraction
                   |
                   v
              Chunking
                   |
                   v
          OpenAI Embeddings
                   |
                   v
             FAISS Store
                   |
                   |
        USER ASKS A QUESTION
                   |
                   v
          Question Embeddings
                   |
                   v
          Similarity Search
                   |
                   v
         Relevant Document Chunks
                   |
                   v
           Context Formatting
                   |
                   v
           Prompt + GPT-4o mini
                   |
                   v
             Output Parser
                   |
                   v
             Final Answer
```

## ⚙️ Key Components

### Text Chunking
- Uses `RecursiveCharacterTextSplitter`.
- Chunk size: 1000 characters.
- Chunk overlap: 200 characters.
- Helps preserve context and improves document retrieval.

### Embedding Model
- Model: `text-embedding-3-small`
- Converts document chunks and user questions into numerical representations.
- The same embedding model is used for both documents and questions.

### Vector Store
- Uses FAISS for storing and searching embeddings.
- Supports similarity-based retrieval of relevant document chunks.

### Retriever
- Uses Maximum Marginal Relevance (MMR).
- Retrieves the top 4 relevant chunks.
- Helps retrieve useful and less repetitive information.

### Language Model
- Model: GPT-4o mini.
- Temperature: 0.3.
- Maximum tokens: 1000.
- Generates answers based on retrieved document context.

### Prompt Instructions
The LLM is instructed to:
- Act as a helpful assistant.
- Answer questions based on the uploaded PDF.
- Provide complete answers with relevant details.
- Avoid using outside knowledge.
- Summarize lengthy information.
- Clearly indicate when the answer is unavailable in the document.

## 💻 Installation and Setup

### Prerequisites
- Python 3.10 or later (use a version compatible with the selected package versions).
- OpenAI API key.
- PyCharm or VS Code.

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/pdf-rag-chatbot.git
cd pdf-rag-chatbot
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows**
```bash
venv\Scripts\activate
```

**Linux / macOS**
```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure OpenAI API Key

Set your OpenAI API key as an environment variable.

**Windows PowerShell**
```powershell
$env:OPENAI_API_KEY="your-api-key"
```

**Linux / macOS**
```bash
export OPENAI_API_KEY="your-api-key"
```

Use environment variables or secure secret storage. Never commit API keys to GitHub.

### 5. Run the Application

```bash
streamlit run rag_chatbot.py
```

Open the local URL displayed in the terminal to access the chatbot.

## 📂 Project Structure

```text
PDF-RAG-Chatbot/
│
├── rag_chatbot.py
├── requirements.txt
├── README.md
├── .gitignore
└── venv/
```

*Note: The project structure above is a suggested layout. Do not upload your virtual environment or API keys to GitHub.*

## 🧪 Example Usage

1. Upload an Amazon quarterly earnings PDF.
2. Ask: "How was Amazon's last quarter result?"
3. The retriever searches the document for relevant information.
4. GPT-4o mini generates a summarized response based on the retrieved content.
5. Ask a question unrelated to the uploaded document, such as Google's quarterly earnings.
6. The chatbot should indicate that the information is unavailable in the document.

## ✨ Key Features

- PDF document upload.
- Automatic text extraction.
- Text chunking with overlap.
- OpenAI embedding generation.
- FAISS vector storage.
- Similarity-based document retrieval.
- Context-based answer generation.
- Prompt-based response control.
- Interactive chatbot interface using Streamlit.

## 🔒 Security Considerations

- Keep OpenAI API keys private.
- Do not commit `.env` files or credentials.
- Follow organizational policies when processing confidential documents.
- Avoid uploading sensitive company information to public AI services without authorization.

## 🎯 Learning Outcomes

Through this project, I gained practical experience with:

- Retrieval-Augmented Generation (RAG).
- Large Language Models (LLMs).
- Text embeddings and vector databases.
- Similarity search and document retrieval.
- Prompt engineering.
- LangChain integrations.
- Building AI applications using Python and Streamlit.

## 🔮 Future Improvements

- Support multiple PDF uploads.
- Add conversation history.
- Display source references for generated answers.
- Support additional document formats.
- Integrate other LLM providers such as Gemini or Claude.
- Improve retrieval accuracy and response quality.

---

**Built using Python, LangChain, OpenAI, FAISS and Streamlit.**
