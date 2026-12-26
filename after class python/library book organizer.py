books = ["Matilda", "The Jungle Book", "Charlotte's Web", "Holes"]

books.append("Wonder")

if "The Jungle Book" in books:
    books.remove("The Jungle Book")

books.sort()

print("Books:", len(books), books)
print("First:", books[0], "| Last:", books[-1])

shelves = ["C1", "H2", "M1", "W3"]

shelf_of = dict(zip(books, shelves))

print("Shelf map:", shelf_of)


def where_is(book):
    return shelf_of.get(book, "Not in this library")


for title in ["Holes", "Dune"]:
    print(title, "->", where_is(title))


librarian = {"name": "Ms. Paula", "desk": "Front"}

librarian["desk"] = "Reading Room"
librarian["books_today"] = len(books)

print("Librarian:", librarian)