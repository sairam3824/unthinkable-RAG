import streamlit as st
import requests

BACKEND_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="AI Research Platform", page_icon="🧠", layout="centered")

st.title("📚 AI-Powered Research Assistant")
st.markdown("Upload your research PDFs and ask questions grounded in them.")

# --- Step 1: Upload PDFs ---
st.subheader("Step 1 · Upload PDF(s)")
uploaded_files = st.file_uploader(
    "Select one or more PDF files",
    type=["pdf"],
    accept_multiple_files=True
)

if uploaded_files and st.button("📤 Upload to Knowledge Base"):
    with st.spinner("Uploading and indexing PDFs..."):
        files = [("files", (f.name, f.getvalue(), "application/pdf")) for f in uploaded_files]
        response = requests.post(f"{BACKEND_URL}/upload", files=files)
    if response.status_code == 200:
        res = response.json()
        st.success("✅ Upload successful!")
        st.json(res)
    else:
        st.error(f"Upload failed: {response.text}")

st.divider()

# --- Step 2: Ask Question ---
st.subheader("Step 2 · Ask a Question Across Uploaded PDFs")
query = st.text_area("Enter your question", placeholder="e.g. What are the two types of LLMs?")

if st.button("🔍 Ask"):
    if not query:
        st.warning("Please enter a question.")
    else:
        with st.spinner("Querying AI Agent..."):
            response = requests.post(f"{BACKEND_URL}/query", data={"prompt": query})
        if response.status_code == 200:
            answer = response.json().get("answer", "")
            st.markdown("### 🧠 Agent’s Answer")
            st.write(answer)
        else:
            st.error(f"Query failed: {response.text}")

