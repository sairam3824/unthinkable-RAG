# 🧠 Unthinkable RAG - AI-Powered Research Assistant

A sophisticated Retrieval-Augmented Generation (RAG) system that combines FastAPI backend with OpenAI's Agent SDK to provide intelligent document-based question answering. Upload research PDFs and get accurate, context-aware responses powered by advanced AI workflows.

![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-Latest-green.svg)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT--5-purple.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-UI-red.svg)
![Node.js](https://img.shields.io/badge/Node.js-Agent%20SDK-orange.svg)

## 🎥 Demo Video

Watch the AI Research Assistant in action:

[![Demo Video](https://img.shields.io/badge/📹-Watch_Demo-red?style=for-the-badge)](https://drive.google.com/file/d/1M7-dGRjdWBuxTZA9CuX26ZS9pmWCHh0A/view?usp=sharing)

*Click above to view the complete demonstration of uploading PDFs and querying the AI agent*


## 🚀 Features

- **📄 PDF Document Processing**: Upload and index multiple research PDFs
- **🔍 Intelligent Search**: Vector-based semantic search across documents
- **🤖 AI-Powered Responses**: GPT-5 powered agent with reasoning capabilities
- **🌐 Modern Web Interface**: Clean, intuitive Streamlit frontend
- **⚡ Fast API Backend**: High-performance FastAPI server
- **🔄 Hybrid Architecture**: Combines OpenAI Files API with Agent SDK
- **📊 Real-time Processing**: Live document indexing and query processing

## 🏗️ Architecture & Flow

```mermaid
graph TB
    A[User Uploads PDFs] --> B[Streamlit Frontend]
    B --> C[FastAPI Backend]
    C --> D[PDF Text Extraction]
    D --> E[OpenAI Files API]
    E --> F[Vector Store Creation]
    F --> G[Document Indexing]
    
    H[User Query] --> B
    B --> I[FastAPI /query endpoint]
    I --> J[Node.js Agent Runner]
    J --> K[OpenAI Agent SDK]
    K --> L[Vector Store Search]
    L --> M[GPT-5 Reasoning]
    M --> N[Contextual Response]
    N --> O[User Interface]
```

### System Flow

1. **Document Ingestion**:
   - User uploads PDF files through Streamlit interface
   - FastAPI backend extracts text using PyMuPDF
   - Documents are uploaded to OpenAI Files API
   - Vector store is created/updated with document embeddings

2. **Query Processing**:
   - User submits question through frontend
   - FastAPI forwards query to Node.js agent runner
   - OpenAI Agent SDK searches vector store for relevant context
   - GPT-5 generates response using retrieved context and reasoning

3. **Response Delivery**:
   - AI-generated answer is returned through the pipeline
   - Streamlit displays formatted response to user

## 🛠️ Technology Stack

### Backend Technologies
- **FastAPI**: Modern, fast web framework for building APIs
- **OpenAI API**: GPT-5 model integration with advanced reasoning
- **OpenAI Agent SDK**: Node.js SDK for agent workflows
- **PyMuPDF (fitz)**: PDF text extraction and processing
- **Uvicorn**: ASGI server for FastAPI

### Frontend Technologies
- **Streamlit**: Rapid web app development framework
- **Python Requests**: HTTP client for API communication

### AI & ML Components
- **OpenAI GPT-5**: Large language model with reasoning capabilities
- **Vector Store**: OpenAI's managed vector database
- **File Search Tool**: Semantic search across indexed documents
- **Agent Reasoning**: Medium-effort reasoning for complex queries

### Development Tools
- **Python 3.11+**: Core programming language
- **Node.js**: JavaScript runtime for agent SDK
- **npm**: Package manager for Node.js dependencies
- **python-dotenv**: Environment variable management

## 📋 Prerequisites

- Python 3.11 or higher
- Node.js (latest LTS version)
- npm (Node Package Manager)
- OpenAI API key
- Git

## 🔧 Installation & Setup

### 1. Clone the Repository
```bash
git clone <repository-url>
cd unthinkable-RAG
```

### 2. Python Environment Setup
```bash
# Create virtual environment
conda create -n openai_rag python=3.11 -y
conda activate openai_rag

# Install Python dependencies
pip install -r requirements.txt
```

### 3. Node.js Dependencies
```bash
# Install Node.js packages
npm install
```

### 4. Environment Configuration
Create a `.env` file in the root directory:
```env
OPENAI_API_KEY=your_openai_api_key_here
VECTOR_STORE_NAME=research_knowledgebase
```

### 5. Verify Installation
```bash
# Check Python version
python --version

# Check Node.js version
node -v
npm -v
```

## 🚀 Running the Application

### Option 1: Development Mode (Recommended)

**Terminal 1 - Backend Server:**
```bash
conda activate openai_rag
uvicorn app:app --reload --host 0.0.0.0 --port 8000
```

**Terminal 2 - Frontend Interface:**
```bash
conda activate openai_rag
streamlit run frontend.py --server.port 8501
```

### Option 2: Production Mode
```bash
# Start backend
npm run start

# In another terminal, start frontend
streamlit run frontend.py
```

## 📖 Usage Guide
<img width="1687" height="856" alt="image" src="https://github.com/user-attachments/assets/6b4c161e-606f-469c-9375-11cb9b16577c" />

### Step 1: Access the Interface
1. Open your browser and navigate to `http://localhost:8501`
2. You'll see the AI Research Platform interface

<img width="954" height="736" alt="image" src="https://github.com/user-attachments/assets/cb7648c1-e570-45e0-9e29-dbe3dc817c76" />

*Upload PDFs and interact with the AI-powered research assistant*

### Step 2: Upload Documents
1. Click "Browse files" to select PDF documents
2. Choose one or more research papers, articles, or documents
3. Click "📤 Upload to Knowledge Base"
4. Wait for the indexing process to complete
<img width="863" height="806" alt="image" src="https://github.com/user-attachments/assets/88758ff7-b9e0-4ced-a9bb-323a19035ced" />

### Step 3: Ask Questions
1. Enter your question in the text area
2. Examples of good questions:
   - "What are the main findings in this research?"
   - "Summarize the methodology used in the studies"
   - "What are the key limitations mentioned?"
3. Click "🔍 Ask" to get AI-powered responses
<img width="729" height="780" alt="image" src="https://github.com/user-attachments/assets/f61a8455-3370-49ea-a994-5af06ba8c9c3" />

*Ask questions about your uploaded documents and receive detailed AI-powered answers with citations*

## 🔌 API Endpoints

### FastAPI Backend (`http://localhost:8000`)

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Health check endpoint |
| `/upload` | POST | Upload PDF files to vector store |
| `/query` | POST | Query the AI agent with a question |

#### Upload Endpoint
```bash
curl -X POST "http://localhost:8000/upload" \
  -H "accept: application/json" \
  -H "Content-Type: multipart/form-data" \
  -F "files=@document1.pdf" \
  -F "files=@document2.pdf"
```

#### Query Endpoint
```bash
curl -X POST "http://localhost:8000/query" \
  -H "accept: application/json" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "prompt=What is the main conclusion of the research?"
```

## 🔧 Configuration

### Environment Variables
- `OPENAI_API_KEY`: Your OpenAI API key (required)
- `VECTOR_STORE_NAME`: Name for the vector store (default: "research_knowledgebase")

### Agent Configuration
The AI agent is configured in `run_agent.js`:
- **Model**: GPT-5 with reasoning capabilities
- **Reasoning Effort**: Medium (balanced performance/quality)
- **Vector Store ID**: Configured for document search
- **Instructions**: Optimized for research document analysis

![AI Agent Workflow Configuration](https://via.placeholder.com/800x600/1a1a1a/ffffff?text=AI+Agent+Workflow+Configuration)
*Visual workflow builder showing agent configuration with GPT-5 model and vector store integration*

## 📁 Project Structure

```
unthinkable-RAG/
├── app.py                 # FastAPI backend server
├── frontend.py            # Streamlit web interface
├── run_agent.js          # Node.js agent runner
├── requirements.txt       # Python dependencies
├── package.json          # Node.js dependencies
├── .env                  # Environment variables (create this)
├── faiss_indexes/        # Vector store indexes
│   └── research_knowledgebase/
├── uploads/              # Temporary file storage
├── __pycache__/          # Python cache files
├── node_modules/         # Node.js dependencies
└── README.md            # This file
```

## 🐛 Troubleshooting

### Common Issues

**1. OpenAI API Key Error**
```bash
Error: OpenAI API key not found
```
**Solution**: Ensure your `.env` file contains a valid `OPENAI_API_KEY`

**2. PDF Upload Fails**
```bash
Error: File upload failed
```
**Solution**: Verify PDF files are not corrupted and are readable

**3. Agent Query Timeout**
```bash
Error: No output from agent
```
**Solution**: Check OpenAI API quota and ensure vector store is properly indexed

**4. Port Already in Use**
```bash
Error: Port 8000 already in use
```
**Solution**: Change port in uvicorn command or kill existing process

### Debug Mode
Enable debug logging by setting environment variable:
```bash
export DEBUG=1
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the Apache License 2.0 - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- OpenAI for providing the powerful GPT-5 model and Agent SDK
- FastAPI team for the excellent web framework
- Streamlit for the intuitive web interface framework
- PyMuPDF for robust PDF processing capabilities

## 📞 Support

For support, please open an issue in the GitHub repository or contact the development team.

---

**Built with ❤️ by the Unthinkable team**
