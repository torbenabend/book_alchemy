"""
Database models for the library application.

This module defines the SQLAlchemy ORM models for authors and books,
including their attributes and relationships. It also initializes
the shared SQLAlchemy database instance used across the application.
"""
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import Column, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

db = SQLAlchemy()

class Author(db.Model):
    """
    Represents an author in the library system.

    Attributes:
        author_id (int): Primary key, unique identifier for the author.
        name (str): Full name of the author.
        birth_date (str): Birth date of the author.
        date_of_death (str): Date of death of the author, if applicable.

    Relationships:
        books (list[Book]): List of books written by the author.
    """
    __tablename__ = "authors"

    author_id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String)
    birth_date = Column(String)
    date_of_death = Column(String)

    books = relationship("Book", back_populates="author")

    def __str__(self):
        """
        Return a human-readable string representation of the author.

        Returns:
            str: Author name and ID.
        """
        return f"{self.name} (ID: {self.author_id})"


class Book(db.Model):
    """
    Represents a book in the library system.

    Attributes:
        book_id (int): Primary key, unique identifier for the book.
        isbn (str): ISBN number of the book.
        title (str): Title of the book.
        publication_year (int): Year the book was published.
        author_id (int): Foreign key referencing the associated author.

    Relationships:
        author (Author): The author of the book.
    """
    __tablename__ = "books"

    book_id = Column(Integer, primary_key=True, autoincrement=True)
    isbn = Column(String)
    title = Column(String)
    publication_year = Column(Integer)
    author_id = Column(Integer, ForeignKey("authors.author_id"))

    author = relationship("Author", back_populates="books")

    def __str__(self):
        """
        Return a human-readable string representation of the book.

        Returns:
            str: Book title and publication year.
        """
        return f"{self.title} ({self.publication_year})"
