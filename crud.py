
from sqlalchemy.orm import Session
from sqlalchemy import or_

from app.models import Book
from app.schemas import BookCreate, BookUpdate


def create_book(db: Session, book_data: BookCreate):
    book = Book(**book_data.model_dump())

    db.add(book)
    db.commit()
    db.refresh(book)

    return book


def get_all_books(db: Session, skip: int = 0, limit: int = 100):
    return (
        db.query(Book)
        .offset(skip)
        .limit(limit)
        .all()
    )


def get_book_by_id(db: Session, book_id: int):
    return db.query(Book).filter(Book.id == book_id).first()


def search_books(db: Session, keyword: str):
    return (
        db.query(Book)
        .filter(
            or_(
                Book.title.ilike(f"%{keyword}%"),
                Book.author.ilike(f"%{keyword}%")
            )
        )
        .all()
    )


def update_book(
    db: Session,
    book: Book,
    book_data: BookUpdate
):
    update_data = book_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(book, key, value)

    db.commit()
    db.refresh(book)

    return book


def delete_book(db: Session, book: Book):
    db.delete(book)
    db.commit()
