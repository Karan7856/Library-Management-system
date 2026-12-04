books = ["Python", "Java", "Data Science", "DBMS"]

def search_book(name):
    if name in books:
        return "Book is available"
    return "Book not found"

print(search_book("Python"))
