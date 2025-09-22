# app/models.py
from sqlalchemy import Column, Integer, String, Date, Text, ForeignKey, CheckConstraint
from sqlalchemy.orm import relationship
from .database import Base

class Member(Base):
    __tablename__ = "members"

    member_id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), nullable=False, unique=True)
    phone = Column(String(20))
    join_date = Column(Date)

    loans = relationship("Loan", back_populates="member", cascade="all, delete-orphan")


class Book(Base):
    __tablename__ = "books"

    book_id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    author = Column(String(150))
    isbn = Column(String(50), nullable=False, unique=True)
    published_year = Column(Integer)
    copies_available = Column(Integer, nullable=False, default=1)

    loans = relationship("Loan", back_populates="book", cascade="all, delete-orphan")


class Loan(Base):
    __tablename__ = "loans"

    loan_id = Column(Integer, primary_key=True, index=True)
    member_id = Column(Integer, ForeignKey("members.member_id", ondelete="CASCADE"), nullable=False)
    book_id = Column(Integer, ForeignKey("books.book_id", ondelete="CASCADE"), nullable=False)
    loan_date = Column(Date)
    return_date = Column(Date)

    member = relationship("Member", back_populates="loans")
    book = relationship("Book", back_populates="loans")
