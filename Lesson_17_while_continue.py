"""
03.05.2026
PYTHON LESSONS
Lesson_17_INPUT_and_WHILE
Otabek Nuraliyev
"""
# Continue in while loop example

number = 0

while number < 20:
    number += 1

    if number % 3 != 0:
        continue

    print(number)