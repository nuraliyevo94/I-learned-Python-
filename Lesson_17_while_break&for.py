"""
03.05.2026
PYTHON LESSONS
Lesson_17_INPUT_and_WHILE
Otabek Nuraliyev
"""
# break in for loop

numbers = list(range(1, 15))

for number in numbers:
    if number == 6:
        break
    print(f"The square of {number} is {number ** 2}")