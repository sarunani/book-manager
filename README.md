
# Book Manager API

## Project Description

Book Manager is a RESTful API application built using FastAPI and Python that allows users to manage a collection of books. It provides CRUD (Create, Read, Update, and Delete) operations to add new books, retrieve all books, get book details by ID, update existing book information, delete books, and search books by title or author. The application uses SQLAlchemy as the ORM for database operations, SQLite for data storage, and Pydantic for request validation and response serialization. It also provides interactive API documentation through Swagger UI and supports automated testing using Pytest.

## Technologies Used

- Python 3.10+
- FastAPI
- Uvicorn
- SQLAlchemy
- SQLite
- Pydantic
- Pytest
- HTTPX

## Project Structure

```text
book-manager/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── crud.py
│   │
│   └── routers/
│       ├── __init__.py
│       └── books.py
│
├── tests/
│   └── test_books.py
│
├── pyproject.toml
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone <repository-url>
cd book-manager
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

**Windows:**

```bash
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 4. Install dependencies

Install the project and development dependencies:

```bash
pip install -e ".[dev]"
```

### 5. Run the application

Start the FastAPI development server:

```bash
uvicorn app.main:app --reload
```

The application will start at:

```text
http://127.0.0.1:8000
```

## API Documentation

FastAPI automatically generates interactive API documentation.

**Swagger UI:**

```text
http://127.0.0.1:8000/docs
```

**ReDoc:**

```text
http://127.0.0.1:8000/redoc
```

## Available API Endpoints

| HTTP Method | Endpoint | Description |
|---|---|---|
| POST | `/books/` | Create a new book |
| GET | `/books/` | Retrieve all books |
| GET | `/books/{book_id}` | Retrieve a book by ID |
| GET | `/books/search?keyword=python` | Search books |
| PUT | `/books/{book_id}` | Update book details |
| DELETE | `/books/{book_id}` | Delete a book |
| GET | `/health` | Check application health |

## Example Request

### Create a Book

**POST** `/books/`

Request Body:

```json
{
    "title": "Clean Code",
    "author": "Robert C. Martin",
    "description": "A handbook of agile software craftsmanship",
    "price": 35.50,
    "published_year": 2008
}
```

## Running Tests

Run the automated test suite using Pytest:

```bash
pytest -v
```

