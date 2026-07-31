import os
from fastapi import UploadFile
from app.config import settings


async def save_file(file: UploadFile):
    os.makedirs(settings.UPLOAD_FOLDER, exist_ok=True)
    safe_filename = os.path.basename(file.filename)
    file_path = os.path.join(settings.UPLOAD_FOLDER, safe_filename)
    with open(file_path, "wb") as f:
        content = await file.read()
        f.write(content)
    return file_path
