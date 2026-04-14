import pandas as pd
from PyPDF2 import PdfReader
import docx
from typing import List

def parse_participants_excel(file_path: str) -> List[dict]:
    df = pd.read_excel(file_path)
    return df.to_dict(orient='records')

def parse_participants_pdf(file_path: str) -> List[dict]:
    reader = PdfReader(file_path)
    text = " ".join([page.extract_text() for page in reader.pages])
    # Implement parsing logic for emails/names
    return []

def parse_questions_pdf(file_path: str) -> List[dict]:
    reader = PdfReader(file_path)
    text = " ".join([page.extract_text() for page in reader.pages])
    # Implement parsing logic for questions/options/answers
    return []

def parse_questions_word(file_path: str) -> List[dict]:
    doc = docx.Document(file_path)
    text = " ".join([para.text for para in doc.paragraphs])
    # Implement parsing logic for questions/options/answers
    return []
