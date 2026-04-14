from pydantic import BaseModel, EmailStr
from typing import List, Optional
from datetime import datetime

class UserBase(BaseModel):
    email: EmailStr
    name: str

class UserCreate(UserBase):
    is_staff: bool = False

class UserOut(UserBase):
    id: int
    is_staff: bool
    class Config:
        orm_mode = True

class TestBase(BaseModel):
    title: str
    description: Optional[str]
    expiry: datetime

class TestCreate(TestBase):
    pass

class TestOut(TestBase):
    id: int
    creator_id: int
    class Config:
        orm_mode = True

class QuestionBase(BaseModel):
    text: str
    options: List[str]
    answer: str

class QuestionCreate(QuestionBase):
    pass

class QuestionOut(QuestionBase):
    id: int
    test_id: int
    class Config:
        orm_mode = True

class SubmissionBase(BaseModel):
    answers: List[str]

class SubmissionCreate(SubmissionBase):
    pass

class SubmissionOut(SubmissionBase):
    id: int
    test_id: int
    student_id: int
    submitted_at: datetime
    score: Optional[int]
    class Config:
        orm_mode = True
