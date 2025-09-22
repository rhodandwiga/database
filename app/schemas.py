# app/schemas.py
from pydantic import BaseModel
from typing import Optional

# Pydantic v2: use model_config for ORM
# -----------------------
# Member schemas
# -----------------------
class MemberBase(BaseModel):
    name: str
    email: str
    phone: Optional[str] = None

class MemberCreate(MemberBase):
    pass

class MemberRead(MemberBase):
    member_id: int

    model_config = {"from_attributes": True}


# -----------------------
# Book schemas
# -----------------------
class BookBase(BaseModel):
    title: str
    author: Optional[str] = None
    isbn: str
    published_year: Optional[int] = None
    copies_available: Optional[int] = 1

class BookCreate(BookBase):
    pass

class BookRead(BookBase):
    book_id: int

    model_config = {"from_attributes": True}


# -----------------------
# Loan schemas
# -----------------------
class LoanBase(BaseModel):
    member_id: int
    book_id: int
    loan_date: Optional[str] = None  # ISO date string
    return_date: Optional[str] = None

class LoanCreate(LoanBase):
    pass

class LoanRead(LoanBase):
    loan_id: int

    model_config = {"from_attributes": True}
