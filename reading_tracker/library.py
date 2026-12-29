from reading_tracker.models import create_book
from reading_tracker.storage import load_books, save_books


def get_books():
    return load_books()


def add_book(title, author):
    books = load_books()

    book = create_book(title, author)
    books.append(book)

    save_books(books)

    return book


def mark_book_read(title):
    books = load_books()

    for book in books:
        if book["title"].lower() == title.lower():
            book["read"] = True
            save_books(books)
            return True

    return False


def search_books(query):
    books = load_books()
    query = query.lower()

    return [
        book for book in books
        if query in book["title"].lower()
        or query in book["author"].lower()
    ]


def get_stats():
    books = load_books()
    total = len(books)
    read = sum(1 for book in books if book["read"])
    unread = total - read
    completion = round(read / total * 100) if total else 0

    return {
        "total": total,
        "read": read,
        "unread": unread,
        "completion": completion,
    }