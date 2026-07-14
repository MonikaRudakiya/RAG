import os

def allowed_file(filename:str)->bool:
    """check if the uploaded file is a PDF.
    """
    return filename.lower().endswith(".pdf")

def get_file_extension(filename:str)->str:
    """return the file extension."""
    return os.path.splitext(filename)[1].lower()