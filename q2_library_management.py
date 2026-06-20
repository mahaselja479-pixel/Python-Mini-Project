
def add_book(catalog, book_id, title, author, year):
    catalog[book_id] = (title, author, year)
    print(f"Book '{title}' added successfully.")

def borrow_book(catalog, borrowed_books, book_id):
    if book_id not in catalog:
        print("Book does not exist.")
    elif book_id in borrowed_books:
        print("Book already borrowed.")
    else:
        borrowed_books.append(book_id)
        print(f"Book ID {book_id} borrowed successfully.")

def return_book(borrowed_books, book_id):
    if book_id in borrowed_books:
        borrowed_books.remove(book_id)
        print(f"Book ID {book_id} returned successfully.")
    else:
        print("Book was not borrowed.")

def register_member(members, member_id):
    members.add(member_id)
    print(f"Member {member_id} registered.")

def show_available(catalog, borrowed_books):
    print("\nAvailable Books:")
    
    for book_id, details in catalog.items():
        if book_id not in borrowed_books:
            title, author, year = details
            print(f"ID: {book_id}")
            print(f"Title: {title}")
            print(f"Author: {author}")
            print(f"Year: {year}")
            print("-" * 30)

def main():
    catalog = {}
    borrowed_books = []
    members = set()

    add_book(catalog, 101, "Python Programming", "Guido van Rossum", 1991)
    add_book(catalog, 102, "Data Structures", "Narasimha Karumanchi", 2010)
    add_book(catalog, 103, "Machine Learning", "Tom Mitchell", 1997)
    add_book(catalog, 104, "Database Systems", "Korth", 2015)

    print("\n")

    register_member(members, 1)
    register_member(members, 2)
    register_member(members, 3)

    register_member(members, 2)

    print("\nMembers:", members)

    print("\n")

    borrow_book(catalog, borrowed_books, 101)
    borrow_book(catalog, borrowed_books, 103)

    print("\nBorrowed Books:", borrowed_books)

    print("\n")

    return_book(borrowed_books, 101)

    print("\nBorrowed Books After Return:", borrowed_books)

    print("\n")

    show_available(catalog, borrowed_books)


main()