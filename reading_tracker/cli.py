import argparse

from reading_tracker.library import (
    add_book,
    get_books,
    get_stats,
    mark_book_read,
    search_books
)


def main():
    parser = argparse.ArgumentParser(
        description="A simple reading tracker"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    add_parser = subparsers.add_parser("add")
    add_parser.add_argument("title")
    add_parser.add_argument("author")

    subparsers.add_parser("list")

    read_parser = subparsers.add_parser("read")
    read_parser.add_argument("title")

    search_parser = subparsers.add_parser("search")
    search_parser.add_argument("query")

    subparsers.add_parser("stats")

    args = parser.parse_args()

    if args.command == "add":
        book = add_book(args.title, args.author)
        print(f"Added: {book['title']}")

    elif args.command == "list":
        books = get_books()

        if not books:
            print("Your reading list is empty.")
            return

        for book in books:
            status = "Read" if book["read"] else "Unread"
            print(f"{book['title']} by {book['author']} [{status}]")

    elif args.command == "read":
        success = mark_book_read(args.title)

        if success:
            print(f"Marked '{args.title}' as read.")
        else:
            print("Book not found.")

    elif args.command == "search":
        results = search_books(args.query)

        for book in results:
            print(f"{book['title']} by {book['author']}")

    elif args.command == "stats":
        stats = get_stats()
        print(f"Total books: {stats['total']}")
        print(f"Read: {stats['read']}")
        print(f"Unread: {stats['unread']}")
        print(f"Completion: {stats['completion']}%")


if __name__ == "__main__":
    main()