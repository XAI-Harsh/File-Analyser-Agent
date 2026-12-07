from pathlib import Path
from pypdf import PdfReader

def load_document(file_path):
    file_path=Path(file_path)

    if file_path.suffix.lower()==".txt":
        text= file_path.read_text(encoding="utf-8")

    elif file_path.suffix.lower()==".pdf":
        reader=PdfReader(file_path)
        text=""
        for page in reader.pages:
            text+=page.extract_text() or ""
            
    else:
        raise ValueError("Unsupported file Format")
    return text