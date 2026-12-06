
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.database import get_db
from app import crud, schemas

router = APIRouter(
    prefix="/books",
    tags=["Books"]
)


@router.post(
    "/",
    response_model=schemas.BookResponse,
    status_code=status.HTTP_201_CREATED
)
def create_book(
    book: schemas.BookCreate,
    db: Session = Depends(get_db)
):
    return crud.create_book(db, book)


@router.get(
    "/",
    response_model=list[schemas.BookResponse]
)
def get_books(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=100),
    db: Session = Depends(get_db)
):
    return crud.get_all_books(db, skip, limit)


@router.get(
    "/search",
    response_model=list[schemas.BookResponse]
)
def search_books(
    keyword: str = Query(min_length=1),
    db: Session = Depends(get_db)
):
    return crud.search_books(db, keyword)


@router.get(
    "/{book_id}",
    response_model=schemas.BookResponse
)
def get_book(
    book_id: int,
    db: Session = Depends(get_db)
):
    book = crud.get_book_by_id(db, book_id)

    if not book:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Book not found"
        )

    return book


@router.put(
    "/{book_id}",
    response_model=schemas.BookResponse
)
def update_book(
    book_id: int,
    book_data: schemas.BookUpdate,
    db: Session = Depends(get_db)
):
    book = crud.get_book_by_id(db, book_id)

    if not book:
        raise HTTPException(
            status_code=404,
            detail="Book not found"
        )

    return crud.update_book(db, book, book_data)


@router.delete(
    "/{book_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_book(
    book_id: int,
    db: Session = Depends(get_db)
):
    book = crud.get_book_by_id(db, book_id)

    if not book:
        raise HTTPException(
            status_code=404,
            detail="Book not found"
        )

    crud.delete_book(db, book)
