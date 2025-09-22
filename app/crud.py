# app/crud.py
from sqlalchemy.orm import Session
from . import models, schemas
from datetime import date

# -- Members
def create_member(db: Session, member_in: schemas.MemberCreate):
    m = models.Member(
        name=member_in.name,
        email=member_in.email,
        phone=member_in.phone,
        join_date=date.today()
    )
    db.add(m)
    db.commit()
    db.refresh(m)
    return m

def get_members(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Member).offset(skip).limit(limit).all()

def get_member(db: Session, member_id: int):
    return db.query(models.Member).filter(models.Member.member_id == member_id).first()

def delete_member(db: Session, member_id: int):
    m = get_member(db, member_id)
    if not m:
        return None
    db.delete(m)
    db.commit()
    return m

# -- Books
def create_book(db: Session, book_in: schemas.BookCreate):
    b = models.Book(
        title=book_in.title,
        author=book_in.author,
        isbn=book_in.isbn,
        published_year=book_in.published_year,
        copies_available=book_in.copies_available or 1
    )
    db.add(b)
    db.commit()
    db.refresh(b)
    return b

def get_books(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Book).offset(skip).limit(limit).all()

def get_book(db: Session, book_id: int):
    return db.query(models.Book).filter(models.Book.book_id == book_id).first()

def update_book_copies(db: Session, book_id: int, delta: int):
    b = get_book(db, book_id)
    if not b:
        return None
    b.copies_available = max(0, (b.copies_available or 0) + delta)
    db.add(b)
    db.commit()
    db.refresh(b)
    return b

# -- Loans
def create_loan(db: Session, loan_in: schemas.LoanCreate):
    # Optionally check copies available
    book = get_book(db, loan_in.book_id)
    if book is None:
        raise ValueError("Book not found")
    if (book.copies_available or 0) <= 0:
        raise ValueError("No copies available")

    ln = models.Loan(
        member_id=loan_in.member_id,
        book_id=loan_in.book_id,
        loan_date=date.today()
    )
    # decrement copies
    book.copies_available = (book.copies_available or 0) - 1
    db.add(ln)
    db.add(book)
    db.commit()
    db.refresh(ln)
    return ln

def return_loan(db: Session, loan_id: int):
    ln = db.query(models.Loan).filter(models.Loan.loan_id == loan_id).first()
    if not ln:
        return None
    # update return_date and increment copies
    ln.return_date = date.today()
    book = get_book(db, ln.book_id)
    if book:
        book.copies_available = (book.copies_available or 0) + 1
        db.add(book)
    db.add(ln)
    db.commit()
    db.refresh(ln)
    return ln

def get_loans(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Loan).offset(skip).limit(limit).all()
