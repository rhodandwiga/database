# app/main.py
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from . import models, schemas, crud
from .database import engine, Base, get_db

# Create tables (if not present)
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Library Management API")

@app.get("/")
def welcome():
    return {"message": "🎉 Library API running. See /docs for API explorer."}

# -- Members endpoints
@app.post("/members/", response_model=schemas.MemberRead)
def api_create_member(member: schemas.MemberCreate, db: Session = Depends(get_db)):
    # check existing email
    existing = db.query(models.Member).filter(models.Member.email == member.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")
    return crud.create_member(db, member)

@app.get("/members/", response_model=list[schemas.MemberRead])
def api_list_members(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_members(db, skip, limit)

@app.get("/members/{member_id}", response_model=schemas.MemberRead)
def api_get_member(member_id: int, db: Session = Depends(get_db)):
    m = crud.get_member(db, member_id)
    if not m:
        raise HTTPException(status_code=404, detail="Member not found")
    return m

@app.delete("/members/{member_id}")
def api_delete_member(member_id: int, db: Session = Depends(get_db)):
    m = crud.delete_member(db, member_id)
    if not m:
        raise HTTPException(status_code=404, detail="Member not found")
    return {"ok": True, "deleted_id": member_id}


# -- Books endpoints
@app.post("/books/", response_model=schemas.BookRead)
def api_create_book(book: schemas.BookCreate, db: Session = Depends(get_db)):
    # check isbn uniqueness
    existing = db.query(models.Book).filter(models.Book.isbn == book.isbn).first()
    if existing:
        raise HTTPException(status_code=400, detail="ISBN already exists")
    return crud.create_book(db, book)

@app.get("/books/", response_model=list[schemas.BookRead])
def api_list_books(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_books(db, skip, limit)

@app.get("/books/{book_id}", response_model=schemas.BookRead)
def api_get_book(book_id: int, db: Session = Depends(get_db)):
    b = crud.get_book(db, book_id)
    if not b:
        raise HTTPException(status_code=404, detail="Book not found")
    return b

# adjust book copies (positive delta increases, negative decreases)
@app.patch("/books/{book_id}/copies", response_model=schemas.BookRead)
def api_update_book_copies(book_id: int, delta: int, db: Session = Depends(get_db)):
    b = crud.update_book_copies(db, book_id, delta)
    if not b:
        raise HTTPException(status_code=404, detail="Book not found")
    return b


# -- Loans endpoints
@app.post("/loans/", response_model=schemas.LoanRead)
def api_create_loan(loan: schemas.LoanCreate, db: Session = Depends(get_db)):
    # ensure member and book exist
    if not crud.get_member(db, loan.member_id):
        raise HTTPException(status_code=404, detail="Member not found")
    if not crud.get_book(db, loan.book_id):
        raise HTTPException(status_code=404, detail="Book not found")
    try:
        return crud.create_loan(db, loan)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/loans/{loan_id}/return", response_model=schemas.LoanRead)
def api_return_loan(loan_id: int, db: Session = Depends(get_db)):
    ln = crud.return_loan(db, loan_id)
    if not ln:
        raise HTTPException(status_code=404, detail="Loan not found")
    return ln

@app.get("/loans/", response_model=list[schemas.LoanRead])
def api_list_loans(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_loans(db, skip, limit)
