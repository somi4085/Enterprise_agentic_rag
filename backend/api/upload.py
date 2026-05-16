from fastapi import APIRouter, UploadFile
import os

from backend.memory.vector_store import store_embeddings

router = APIRouter()

UPLOAD_DIR = "documents"

os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/upload")

async def upload_pdf(file: UploadFile):

    file_path = f"{UPLOAD_DIR}/{file.filename}"

    with open(file_path, "wb") as f:

        content = await file.read()

        f.write(content)

    store_embeddings(file_path)

    return {
        "filename": file.filename,
        "status": "processed"
    }