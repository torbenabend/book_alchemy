from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import Column, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

db = SQLAlchemy()

class Author(db.Model):
    __tablename__ = "authors"

    author_id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String)
    birth_date = Column(String)
    date_of_death = Column(String)

    books = relationship("Book", back_populates="author")

    def __str__(self):
        return f"{self.name} (ID: {self.author_id})"


class Book(db.Model):
    __tablename__ = "books"

    book_id = Column(Integer, primary_key=True, autoincrement=True)
    isbn = Column(String)
    title = Column(String)
    publication_year = Column(Integer)
    author_id = Column(Integer, ForeignKey("authors.author_id"))

    author = relationship("Author", back_populates="books")

    def __str__(self):
        return f"{self.title} ({self.publication_year})"
