import os
from fastapi import UploadFile
from app.config import settings

async def save_file(file: UploadFile):
    file_path = os.path.join(settings.UPLOAD_FOLDER, file.filename)
    with open(file_path, "wb") as f:
        content = await file.read()
        f.write(content)
    return file_path