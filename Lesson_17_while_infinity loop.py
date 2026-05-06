"""
03.05.2026
PYTHON LESSONS
Lesson_17_INPUT_and_WHILE
Otabek Nuraliyev
"""


"""
1. Ask the user to enter their favorite books. When the user types the word 
"stop," terminate the program.
"""
books = []

while True:
    book = input("Enter your favorite book >>> ")
    if book == "exit" or book == "quit":
        break
    else:
        books.append(book)

print("Your favorite books:")
for number, favorite_book in enumerate(books, start=1):
    print(f"{number}. {favorite_book.title()}")