# x = 10
# print(type(x))    # <class 'int'>
# x = "ten"
# print(type(x))    # <class 'str'>

# a = [1, 2]
# b = a
# b.append(3)
# print(a)          # [1, 2, 3]


# def rename(title):
#     title = title + " (2nd edition)"

# name = "Clean Code"
# rename(name)
# print(name)       # Clean Code


# def add_tag(tag, tags = None):
#     if tags is None:
#         tags = []
#     tags.append(tag)
#     return tags 

# print(add_tag("Pen"))
# print(add_tag("Paper"))

# def double(n : int) -> int :
#     return n+2

# print(double(2))


# def show_copies(copies):

#     if copies is None:
#             return "Unknown"
#     else:
#         return f"{copies} left"


# print(show_copies(3))
# print(show_copies(0))
# print(show_copies(None))

# def triple(n: int) -> int:
#     return n * 3

# print(triple(4))
# print(triple("ab"))
# print("4" + 4)




# title = "  the pragmatic programmer  "
# print(title.strip().title())     # The Pragmatic Programmer
# print("prag" in title.lower())   # True

# t = "Python"
# print(t[0], t[-1])     # P n      first and last
# print(t[0:3])          # Pyt      start included, end not included
# print(len(t))          # 6

# price = 12.5
# print(f"{t} costs {price:.2f}")   # Python costs 12.50

# book = {"title": "Dune", "year": 1965}
# print(book["title"])        # Dune
# print(book.get("isbn"))     # None, instead of an error

# for key, value in book.items():
#     print(key, value)

# text = input("Year: ")
# try:
#     year = int(text)
# except ValueError:
#     print("Please type a number")
# else:
#     print(f"Next year is {year + 1}")

# def set_copies(copies):
#     if copies < 0:
#         raise ValueError("Copies cannot be negative")
#     return copies

# try:
#     result = set_copies(-2)
# except ValueError as error:
#     print(f"Problem: {error}")       # Problem: Copies cannot be negative
# else:
#     print(f"Saved {result} copies")


def do_upper(name):
    name = name.strip()
    if not name:
        raise ValueError("Name can not be empty")
    first = name[0].upper()
    last = name[-1].upper()
    return first+last
   

try:
    print(do_upper("  "))
except ValueError as error:
    print(f" {error}")
else:
    print(f" Done")






