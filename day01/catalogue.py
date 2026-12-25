
def add_book(books, title, author, year, copies=1):
    """Add a book to books and return it."""
    title = title.strip()
    author = author.strip()
    if title == "" or author == "":
        raise ValueError("Author & Title must not be empty")
    if copies < 0:
         raise ValueError("Copies can not be less than 0")
    book = {"title":title, "author":author, "year":year, "copies":copies}
    books.append(book)
    return book

def find_books(books, text):
    """Return the books whose title or author contains text."""
    found_books = []
    if not books:
         return found_books
    
    for b in books:
        if text.lower() in b["title"].lower() or text.lower() in b["author"].lower():
            found_books.append(b)
    
    return found_books

def format_book(book):
    """Return one line of text describing the book."""
    if book["copies"] != 1:
        word = "copies"
    else:
        word = "copy"
    
    return f"{book["title"]} by {book["author"]} ({book["year"]}) - {book["copies"]} {word}"
    

def main():
    books = []
    print("Library catalogue")

    while True:
        print("1. Add  2. List  3. Search  4. Quit")
        choice = input("Choose: ").strip()

        if choice == "4":
            print("Goodbye")
            break
        elif choice == "1":
            try:
                title = input("Title: ")
                author = input("Author: ")
                year = int(input("Year: "))
                copies = int(input("Copies: "))
                book = add_book(books, title, author, year, copies)
            except ValueError as error:
                print(f"Problem: {error}")
            else:
                print(f"Added: {format_book(book)}")
        elif choice == "2":
            if not books:
                print("No books yet")
            else:
                for b in books:
                    print(format_book(b))
        elif choice == "3":
            text = input("Search Text: ")
            found_books = find_books(books, text)
            if len(found_books) < 1:
                print("No Matches")
            else:
                for b in found_books:
                    print(format_book(b))
        else:
            print("Please choose 1, 2, 3 or 4")


if __name__ == "__main__":
    main()