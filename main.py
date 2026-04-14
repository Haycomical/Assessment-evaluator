from fastapi import FastAPI
from routers import staff, student
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Assessment Evaluator")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(staff.router, prefix="/staff", tags=["staff"])
app.include_router(student.router, prefix="/student", tags=["student"])

@app.get("/")
def root():
    return {"message": "Assessment Evaluator API"}
