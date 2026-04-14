from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship, declarative_base
import datetime

Base = declarative_base()

class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    name = Column(String, nullable=False)
    is_staff = Column(Boolean, default=False)
    # For students: unique link token
    token = Column(String, unique=True, nullable=True)
    token_used = Column(Boolean, default=False)
    allowed = Column(Boolean, default=True)
    tests = relationship('Test', back_populates='creator')
    submissions = relationship('Submission', back_populates='student')

class Test(Base):
    __tablename__ = 'tests'
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(Text)
    expiry = Column(DateTime, nullable=False)
    creator_id = Column(Integer, ForeignKey('users.id'))
    creator = relationship('User', back_populates='tests')
    questions = relationship('Question', back_populates='test')
    submissions = relationship('Submission', back_populates='test')

class Question(Base):
    __tablename__ = 'questions'
    id = Column(Integer, primary_key=True, index=True)
    test_id = Column(Integer, ForeignKey('tests.id'))
    text = Column(Text, nullable=False)
    options = Column(Text, nullable=False)  # JSON string of options
    answer = Column(String, nullable=False) # correct answer key
    test = relationship('Test', back_populates='questions')

class Submission(Base):
    __tablename__ = 'submissions'
    id = Column(Integer, primary_key=True, index=True)
    test_id = Column(Integer, ForeignKey('tests.id'))
    student_id = Column(Integer, ForeignKey('users.id'))
    submitted_at = Column(DateTime, default=datetime.datetime.utcnow)
    answers = Column(Text, nullable=False)  # JSON string of answers
    score = Column(Integer)
    test = relationship('Test', back_populates='submissions')
    student = relationship('User', back_populates='submissions')
