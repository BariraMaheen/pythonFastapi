from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.book_schema import BookCreate, BookUpdate
from app.services.book_service import (
    get_all_books,
    get_book_by_id,
    create_book,
    update_book,
    delete_book,
)
from app.dependencies import get_db, admin_only, get_current_user

router = APIRouter(prefix="/books", tags=["Books"])

# READ → USER + ADMIN
@router.get("/")
def get_books(
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    return get_all_books(db)

# READ SINGLE → USER + ADMIN
@router.get("/{book_id}")
def get_book(
    book_id: int,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    book = get_book_by_id(db, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book

# CREATE → ADMIN ONLY
@router.post("/")
def add_book(
    book: BookCreate,
    db: Session = Depends(get_db),
    admin=Depends(admin_only)
):
    return create_book(db, book.title, book.author)

# UPDATE → ADMIN ONLY
@router.put("/{book_id}")
def update_book_api(
    book_id: int,
    updated: BookUpdate,
    db: Session = Depends(get_db),
    admin=Depends(admin_only)
):
    book = get_book_by_id(db, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")

    return update_book(db, book, updated.title, updated.author)

# DELETE → ADMIN ONLY
@router.delete("/{book_id}")
def delete_book_api(
    book_id: int,
    db: Session = Depends(get_db),
    admin=Depends(admin_only)
):
    book = get_book_by_id(db, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")

    delete_book(db, book)
    return {"message": "Book deleted successfully"}
