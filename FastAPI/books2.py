from fastapi import FastAPI, Path, Query, HTTPException, status
from pydantic import BaseModel, Field
from typing import Optional

app = FastAPI()

class Book:
    id: int
    title: str
    author: str
    description: str
    rating: int
    published_date: int

    def __init__(self,id,title,author,description,rating,published_date):
        self.id = id
        self.title = title
        self.author = author
        self.description = description
        self.rating = rating
        self.published_date = published_date

class BookRequest(BaseModel):
    id: Optional[int] = Field(description='ID is not needed on creation',default=None)
    title: str = Field(min_length=3)
    author: str = Field(min_length=1,max_length=100)
    description: str = Field(min_length=1,max_length=100)
    rating: int = Field(gt=0,lt=6)
    published_date: int = Field(gt=0,lt=2026)
    model_config={
        "json_schema_extra": {
            "example": {
                "title": "Title of the book",
                "author": "Author of the book",
                "description": "Description of the book",
                "rating": 5,
                "published_date": 2026
            }
        }
    }


BOOKS=[
    Book(1,"Computer Science","John Doe","A book about computer science",5,2025),
    Book(2,"Python","Jane Doe","A book about python",4,2023),
    Book(3,"Java","Jim Beam","A book about java",3,2003), 
    Book(4,"C++","John Doe","A book about c++",2,2016), 
    Book(5,"JavaScript","Jane Doe","A book about javascript",1,1926), 
    Book(6,"C#","John Doe","A book about c#",0,2000), 
    Book(7,"Ruby","John Doe","A book about ruby",0,2001)
]

@app.get("/books",status_code=status.HTTP_200_OK)
async def read_all_books():
    return BOOKS

@app.get("/books/published_date/")
async def read_book_by_date(published:int):
    books_to_return=[]
    for book in BOOKS:
        if book.published_date == published:
            books_to_return.append(book)
    return books_to_return

@app.get("/books/{book_id}")
async def read_book_by_id(book_id: int = Path(gt=0)):
    for book in BOOKS:
        if book.id == book_id:
            return book
    raise HTTPException(status_code=404, detail='Item not found')


@app.get("/books/",status_code=status.HTTP_200_OK)
async def read_book_by_rating(rating: int=Query(gt=0 , lt=6  )):
    books_to_return = []
    for book in BOOKS:
        if book.rating == rating:
            books_to_return.append(book)
    return books_to_return


    

@app.post("/create-book",status_code=status.HTTP_201_CREATED)
async def create_book(book_request: BookRequest):
    new_book = Book(**book_request.model_dump())
    BOOKS.append(find_book_by_id(new_book))
    return new_book
    # return BOOKS

@app.put("/books/update-book",status_code=status.HTTP_204_NO_CONTENT)
async def update_book(book: BookRequest):
    book_changed = False
    for i in range(len(BOOKS)):
        if(BOOKS[i].id == book.id):
            BOOKS[i] = book
            book_changed = True
    if not book_changed:
        raise HTTPException(status_code=404, detail='Item not found')

@app.delete("/books/{book_id}",status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(book_id: int = Path(gt=0)):
    book_changed = False
    for i in range(len(BOOKS)):
        if(BOOKS[i].id == book_id):
            BOOKS.pop(i)
            book_changed = True
            break
    if not book_changed:
        raise HTTPException(status_code=404, detail='Item not found')


def find_book_by_id(book: Book):
    if(len(BOOKS) > 0):
        book.id=BOOKS[-1].id+1
    else:
        book.id=1
    
    return book