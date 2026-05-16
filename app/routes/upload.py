from fastapi import APIRouter, UploadFile, File
from app.services.chunker import chunk_text
from app.services.embedding import generate_embeddings
from app.utils.file_handler import save_cleaned_text
from app.services.extractor import extract_text
from app.utils.cleaner import clean_text
from app.services.embedding import generate_embeddings
from app.services.vector_store import VectorStore
from app.services.llm import generate_answer
from fastapi import Body
import os
router = APIRouter()

UPLOAD_DIR = "uploads"
vector_store = None
@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    # Save file
    with open(file_path, "wb") as f:
        content = await file.read()
        f.write(content)

    # Extract text
    text = extract_text(file_path)

    # Clean up the extracted text 
    cleaned_text=clean_text(text);

    # Save cleaned text    
    cleaned_file_path = save_cleaned_text(file.filename, cleaned_text);

    # Chunking process
    chunking_result = chunk_text(cleaned_text);
    
    # Generate embeddings for the chunked text
    embeddings = generate_embeddings(chunking_result);

    # Initialize vector store once
    global vector_store
    if vector_store is None:
        vector_store = VectorStore(dim=len(embeddings[0]));

    # Store
    vector_store.add(embeddings, chunking_result);


    return {
        "status": "success",
        "filename": file.filename
    }

@router.post("/query")
def query_rag(query: str = Body(...)):
    global vector_store

    if vector_store is None:
        return {"error": "No data indexed yet"}

    # Step 1: Embed query
    query_embedding = generate_embeddings([query])[0]

    # Step 2: Retrieve
    chunks = vector_store.search(query_embedding, k=3)

    if not chunks:
        return {"answer": "No relevant information found"}

    # Step 3: LLM generation
    answer = generate_answer(query, chunks)

    return {
        "query": query,
        "answer": answer,
        "context_used": [c[:200] for c in chunks]
    }