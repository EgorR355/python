from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import declarative_base

Base = declarative_base()


class Subject(Base):
    __tablename__ = "subject"
    subject_id = Column(Integer, primary_key=True)
    subject_title = Column(String, nullable=False)


class Student(Base):
    __tablename__ = "student"
    user_id = Column(Integer, primary_key=True)
    level = Column(String, nullable=True)
    education_form = Column(String, nullable=True)
    subject_id = Column(Integer, nullable=True)


class Teacher(Base):
    __tablename__ = "teacher"
    teacher_id = Column(Integer, primary_key=True)
    email = Column(String, nullable=False)
    group_id = Column(Integer, nullable=True)
