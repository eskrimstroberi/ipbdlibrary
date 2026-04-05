from pydantic import BaseModel
from datetime import date


# ===== Author =====
class AuthorBase(BaseModel):
    name: str

class AuthorCreate(AuthorBase):
    pass

class AuthorUpdate(AuthorBase):
    pass

class Author(AuthorBase):
    id: int

    class Config:
        from_attributes = True


# ===== Book =====
class BookBase(BaseModel):
    title: str
    author_id: int

class BookCreate(BookBase):
    pass

class BookUpdate(BookBase):
    pass

class Book(BookBase):
    id: int

    class Config:
        from_attributes = True


# ===== Member =====
class MemberBase(BaseModel):
    name: str

class MemberCreate(MemberBase):
    pass

class MemberUpdate(MemberBase):
    pass

class Member(MemberBase):
    id: int

    class Config:
        from_attributes = True


# ===== Borrowing =====
class BorrowingBase(BaseModel):
    member_id: int
    book_id: int
    borrowed_date: date
    returned_date: date | None = None

class BorrowingCreate(BorrowingBase):
    pass

class BorrowingUpdate(BorrowingBase):
    pass

class Borrowing(BorrowingBase):
    id: int

    class Config:
        from_attributes = True