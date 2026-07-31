from pypdf import PdfReader


# function to extract text from a PDF
def extract_text(file_path: str):

    # read the PDF file
    reader = PdfReader(file_path)
    # store all extracted text
    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""
    return text.strip()
