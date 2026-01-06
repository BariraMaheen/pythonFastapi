from sqlalchemy.orm import Session
from app.models.book import Book

def get_all_books(db: Session):
    return db.query(Book).all()

def get_book_by_id(db: Session, book_id: int):
    return db.query(Book).filter(Book.id == book_id).first()

def create_book(db: Session, title: str, author: str):
    book = Book(title=title, author=author)
    db.add(book)
    db.commit()
    db.refresh(book)
    return book

def update_book(db: Session, book: Book, title: str, author: str):
    book.title = title
    book.author = author
    db.commit()
    db.refresh(book)
    return book

def delete_book(db: Session, book: Book):
    db.delete(book)
    db.commit()
