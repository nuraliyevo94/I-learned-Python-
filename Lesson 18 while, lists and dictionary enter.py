"""
07.05.2026
PYTHON LESSONS
Lesson_18_while_lists_dictionary
Otabek Nuraliyev
"""

print("Let's create a list of your close friends")

names = []
n = 1

while True:
    question = f"Enter the name of your friend {n} >>> "
    name = input(question).lower()
    names.append(name)
    repeat = input("Do you want to add another name? Yes/No >>> ").lower()
    n += 1
    if repeat != "yes":
        break

print("\nYour friends list: ")
for number, name in enumerate(sorted(names), start=1):
    print(f"{number}. {name.title()}")
