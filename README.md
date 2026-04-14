# Assessment Evaluator Backend (FastAPI)

This is a FastAPI backend for an assessment evaluator web application with staff and student profiles.

## Features
- Staff: Create tests, upload participant lists (Excel/PDF), upload questions (PDF/Word), view test insights
- Students: Access tests via unique links, submit answers, view dashboard
- File upload and parsing (Excel, PDF, Word)
- Email sending for unique student links
- SQLAlchemy models for users, tests, questions, submissions

## Setup
1. Create a virtual environment:
   ```powershell
   python -m venv venv
   .\venv\Scripts\activate
   ```
2. Install dependencies:
   ```powershell
   pip install fastapi uvicorn sqlalchemy pydantic python-multipart pandas PyPDF2 python-docx aiofiles jinja2 email-validator
   ```
3. Run the server:
   ```powershell
   uvicorn main:app --reload
   ```

## Project Structure
- `main.py`: FastAPI app entry point
- `models/`: SQLAlchemy models
- `routers/`: API endpoints
- `schemas/`: Pydantic schemas
- `utils/`: File parsing, email utilities

---

Replace placeholder assets (logo, mascot) and configure email credentials before production use.
