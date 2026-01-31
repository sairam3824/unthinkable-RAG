from fastapi import FastAPI, UploadFile, File, Form
from fastapi.responses import JSONResponse
from typing import List
import subprocess   # <- ADDED
import io, os, fitz, shlex
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
app = FastAPI()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Your constants
VECTOR_STORE_NAME = os.getenv("VECTOR_STORE_NAME", "research_knowledgebase")
WORKFLOW_ID = os.getenv("WORKFLOW_ID")  

# ----------------------------
# Helper: Extract text (optional validation)
# ----------------------------
def extract_text_from_pdf_bytes(b: bytes) -> str:
    """Quickly check if PDF contains readable text."""
    try:
        doc = fitz.open(stream=b, filetype="pdf")
        text = ""
        for p in doc:
            text += p.get_text("text") + "\n"
        return text
    except Exception:
        return ""

# ----------------------------
# Helper: Get or create vector store
# ----------------------------
def get_or_create_vector_store(name: str):
    """Find an existing vector store by name, or create one."""
    vs_list = client.vector_stores.list()
    existing = next((v for v in vs_list.data if v.name == name), None)
    if existing:
        return existing
    return client.vector_stores.create(name=name)

# ----------------------------
# Step 1️⃣: Upload PDFs to Vector Store
# ----------------------------
@app.post("/upload")
async def upload_pdfs_to_vectorstore(files: List[UploadFile] = File(...)):
    if not files:
        return JSONResponse({"error": "No files uploaded"}, status_code=400)

    uploaded_file_ids = []
    file_meta = []

    # 1️⃣ Upload each PDF to OpenAI Files API
    for f in files:
        content = await f.read()
        _ = extract_text_from_pdf_bytes(content)  # optional validation

        try:
            uploaded = client.files.create(
                file=(f.filename, io.BytesIO(content)),  # include filename for type recognition
                purpose="assistants"
            )
            fid = uploaded.id
            uploaded_file_ids.append(fid)
            file_meta.append({"filename": f.filename, "file_id": fid})
        except Exception as e:
            return JSONResponse(
                {"error": "File upload failed", "filename": f.filename, "detail": str(e)},
                status_code=500,
            )

    # 2️⃣ Find or create target vector store
    try:
        vs = get_or_create_vector_store(VECTOR_STORE_NAME)
        vs_id = vs.id
    except Exception as e:
        return JSONResponse(
            {"error": "Vector store lookup/create failed", "detail": str(e)}, status_code=500
        )

    # 3️⃣ Attach files to vector store
    try:
        batch = client.vector_stores.file_batches.create(
            vector_store_id=vs_id,
            file_ids=uploaded_file_ids
        )
    except Exception as e:
        return JSONResponse(
            {"error": "Failed to attach files to vector store", "detail": str(e)},
            status_code=500,
        )

    return JSONResponse(
        {
            "message": f"✅ {len(uploaded_file_ids)} file(s) uploaded and indexed in vector store '{VECTOR_STORE_NAME}'",
            "vector_store_id": vs_id,
            "files": file_meta,
            "file_batch_id": batch.id,
        }
    )

# ----------------------------
# Step 2️⃣: Query the Workflow
# ----------------------------
# ---------- QUERY HANDLER ----------
@app.post("/query")
async def query_agent(prompt: str = Form(...)):
    """Call Node.js Agent SDK workflow"""
    if not prompt.strip():
        return JSONResponse({"error": "Prompt cannot be empty."}, status_code=400)
    
    try:
        # Get the vector store ID to pass to the agent
        vs = get_or_create_vector_store(VECTOR_STORE_NAME)
        vs_id = vs.id

        # Merge current environment with the vector store ID
        env = os.environ.copy()
        env["VECTOR_STORE_ID"] = vs_id

        result = subprocess.run(
            ["node", "run_agent.js", prompt],
            capture_output=True,
            text=True,
            env=env
        )
        if result.returncode != 0:
            return JSONResponse({"error": result.stderr}, status_code=500)
        return JSONResponse({"answer": result.stdout.strip()})
    except Exception as e:
        return JSONResponse({"error": str(e)}, status_code=500)


# ----------------------------
# Root Endpoint
# ----------------------------
@app.get("/")
def root():
    return {"message": "🚀 FastAPI Hybrid RAG + Workflow Server is running"}
