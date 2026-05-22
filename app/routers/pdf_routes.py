import os
from fastapi import APIRouter,UploadFile, File
from ..rag import process_pdf, ask_question

router = APIRouter()

UPLOAD_DIR = "app/uploads"

@router.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):

    UPLOAD_DIR = "app/uploads"

    os.makedirs(UPLOAD_DIR, exist_ok=True)

    file_path = f"{UPLOAD_DIR}/{file.filename}"

    with open(file_path, "wb") as f:
        f.write(await file.read())

    return {"message": "PDF uploaded successfully"}

@router.get("/ask")
def ask(query : str):
    response = ask_question(query)

    return {
        "question" : query,
        "answer" : response
    }



