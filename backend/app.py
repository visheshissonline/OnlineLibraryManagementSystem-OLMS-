from flask import Flask, render_template, redirect, url_for, request
from config import Config
from models import db, User, Book
from datetime import datetime, timedelta

app = Flask(__name__)

app.config.from_object(Config)

db.init_app(app)

with app.app_context():
    db.create_all()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        user = User.query.filter_by(
            email=email,
            password=password
        ).first()

        if user:
            return redirect(url_for("dashboard"))

        return "Invalid Email or Password"

    return render_template("login.html")


@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form["name"]

        email = request.form["email"]

        password = request.form["password"]

        new_user = User(
            name=name,
            email=email,
            password=password
        )

        db.session.add(new_user)

        db.session.commit()

        return "User Registered Successfully!"

    return render_template("register.html")

@app.route("/dashboard")
def dashboard():

    total_users = User.query.count()
    total_books = Book.query.count()
    available_books = Book.query.filter_by(available=True).count()
    borrowed_books = Book.query.filter_by(available=False).count()

    return render_template(
        "dashboard.html",
        total_users=total_users,
        total_books=total_books,
        available_books=available_books,
        borrowed_books=borrowed_books
    )

@app.route("/add_book", methods=["GET", "POST"])
def add_book():

    if request.method == "POST":

        title = request.form["title"]

        author = request.form["author"]

        isbn = request.form["isbn"]

        new_book = Book(
            title=title,
            author=author,
            isbn=isbn
        )

        db.session.add(new_book)

        db.session.commit()

        return "Book Added Successfully!"

    return render_template("add_book.html")

@app.route("/view_books")
def view_books():

    search = request.args.get("search")

    if search:

        books = Book.query.filter(
            (Book.title.contains(search)) |
            (Book.author.contains(search)) |
            (Book.isbn.contains(search))
        ).all()

    else:

        books = Book.query.all()

    return render_template(
        "view_books.html",
        books=books
    )
    
@app.route("/borrow/<int:book_id>")
def borrow_book(book_id):

    book = Book.query.get(book_id)

    if book:

        book.available = False

        book.borrow_date = datetime.now()

        book.due_date = datetime.now() + timedelta(days=7)

        db.session.commit()

    return redirect(url_for("view_books"))

@app.route("/return/<int:book_id>")
def return_book(book_id):

    book = Book.query.get(book_id)

    if book:

        if book.due_date and datetime.now() > book.due_date:

            late_days = (datetime.now() - book.due_date).days

            book.fine = late_days * 10

        else:

            book.fine = 0

        book.available = True

        book.borrow_date = None

        book.due_date = None

        db.session.commit()

    return redirect(url_for("view_books"))

@app.route("/delete/<int:book_id>")
def delete_book(book_id):

    book = Book.query.get(book_id)

    if book:
        db.session.delete(book)
        db.session.commit()

    return redirect(url_for("view_books"))

@app.route("/users")
def users():
    users = User.query.all()
    return render_template("users.html", users=users)

@app.route("/reports")
def reports():

    total_users = User.query.count()

    total_books = Book.query.count()

    available_books = Book.query.filter_by(available=True).count()

    borrowed_books = Book.query.filter_by(available=False).count()

    total_fine = db.session.query(db.func.sum(Book.fine)).scalar() or 0

    return render_template(
        "reports.html",
        total_users=total_users,
        total_books=total_books,
        available_books=available_books,
        borrowed_books=borrowed_books,
        total_fine=total_fine
    )


if __name__ == "__main__":
    app.run(debug=True)