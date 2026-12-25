from catalogue import add_book , find_books, format_book

books = []
first = add_book(books, "  Dune ", "Frank Herbert", 1965)
add_book(books, "Clean Code", "Robert C. Martin", 2008, copies=3)

assert len(books) == 2, "add_book should add to the list it was given"
assert first["title"] == "Dune", "add_book should strip spaces and return the book"
assert first["copies"] == 1, "copies should default to 1"
assert len(find_books(books, "dune")) == 1, "search should ignore upper and lower case"
assert len(find_books(books, "martin")) == 1, "search should look at the author too"
assert find_books(books, "xyz") == [], "no match should return an empty list"
assert format_book(books[1]) == "Clean Code by Robert C. Martin (2008) - 3 copies"
assert format_book(first) == "Dune by Frank Herbert (1965) - 1 copy"

try:
    add_book(books, "   ", "Nobody", 2020)
except ValueError:
    pass
else:
    raise AssertionError("a blank title should raise ValueError")

assert len(books) == 2, "a rejected book must not be added"
print("All checks passed")