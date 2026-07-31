from fastapi import APIRouter, UploadFile, File, HTTPException
from app.utils.file_handler import save_file  # import save_file function
from app.services.pdf_loader import extract_text
from app.services.chunking import create_chunks
from app.services.vector_store import store_chunks
from app.utils.helpers import allowed_file

# create router object
router = APIRouter()


# create POST endpoint for uploading PDF
@router.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):

    # check if the uploaded file is a PDF
    if file.content_type != "application/pdf" or not allowed_file(file.filename):
        raise HTTPException(status_code=400, detail="Only PDF files are allowed.")

    # save uploaded PDF
    file_path = await save_file(file)

    # Extract text from PDF
    text = extract_text(file_path)
    if not text:
        raise HTTPException(status_code=400, detail="No readable text found in the PDF.")

    # Create chunks
    chunks = create_chunks(text)

    print("successfully", file)

    # store chunks in chromadb
    store_chunks(chunks, file.filename)

    # Return success response
    return {"message": "File uploaded successfully",
            "filename": file.filename,
            "total_chunks": len(chunks),
            }
