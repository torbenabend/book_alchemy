from flask import flash, Flask, redirect, render_template, request, url_for
from flask_sqlalchemy import SQLAlchemy
import os
from data_models import db, Author, Book

app = Flask(__name__)
app.secret_key = "secret_key"

basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = \
    f"sqlite:///{os.path.join(basedir, 'data/library.sqlite')}"
db.init_app(app)

# Only necessary, if tables in db are not created yet
#with app.app_context():
#  db.create_all()


@app.route("/add_author", methods=["GET", "POST"])
def add_author():
    if request.method == "POST":
        new_author = Author(
            name=request.form.get("name"),
            birth_date=request.form.get("birthdate"),
            date_of_death=request.form.get("date_of_death")
        )
        db.session.add(new_author)
        db.session.commit()
        return "Author was added successfully"
    return render_template("add_author.html")


@app.route("/add_book", methods=["GET", "POST"])
def add_book():
    if request.method == "POST":
        new_book = Book(
            title=request.form.get("title"),
            isbn=request.form.get("isbn"),
            publication_year=request.form.get("publication_year"),
            author_id=request.form.get("author_id")
        )
        db.session.add(new_book)
        db.session.commit()
        return "Book was added successfully"
    authors = db.session.query(Author)
    return render_template("add_book.html", authors=authors)


@app.route("/", methods=["GET", "POST"])
def home():
    books = db.session.query(Book)
    if request.method == "POST":
        sort_by = request.form.get("sort_by")
        if sort_by == "title":
            sort_func = lambda book: book.title.lower()
        else:
            sort_func = lambda book: book.author.name.lower()
        books = sorted(books, key=sort_func)
    return render_template("home.html", books=books)

@app.route("/search", methods=["POST"])
def search_books():
    search_str = request.form.get("search_str")
    books = db.session.query(Book) \
        .filter(Book.title.like(f"%{search_str}%")) \
        .all()
    if books:
        return render_template("home.html", books=books)
    else:
        return "There are no books matching the search criteria"


@app.route("/book/<int:book_id>/delete", methods=["POST"])
def delete_book(book_id):
    book_to_delete = db.session.query(Book) \
    .filter(Book.book_id == book_id).one()
    author_id = book_to_delete.author.author_id
    db.session.query(Book) \
    .filter(Book.book_id == book_id) \
    .delete()

    author = db.session.query(Author) \
    .filter(Author.author_id == author_id).one()
    if not author.books:
        db.session.query(Author) \
            .filter(Author.author_id == author_id).delete()
    db.session.commit()
    flash("Book deleted successfully")
    return redirect(url_for("home"))


if __name__ == '__main__':
    """
    Runs the Flask development server on host 0.0.0.0 and port 5000
    with debug mode enabled.
    """
    app.run(host="0.0.0.0", port=5000, debug=True)
