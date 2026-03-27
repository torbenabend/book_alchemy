from flask import Flask, jsonify, render_template, request
from flask_sqlalchemy import SQLAlchemy
import os
from data_models import db, Author, Book

app = Flask(__name__)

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


if __name__ == '__main__':
    """
    Runs the Flask development server on host 0.0.0.0 and port 5000
    with debug mode enabled.
    """
    app.run(host="0.0.0.0", port=5000, debug=True)
