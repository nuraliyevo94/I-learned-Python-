"""
03.05.2026
PYTHON LESSONS
Lesson_17_INPUT_and_WHILE
Otabek Nuraliyev
"""


"""
 There are several logical errors in the program below. In some specific 
 cases, the loop becomes infinite. Can you fix the errors?
 
 prompt = "A program that returns the square root of the entered number.\n"
prompt += "Enter a positive number "
prompt += "(type 'exit' to stop the program): "

while True:
    value = input(prompt)
    if value < 0:
        continue
    elif value == 'Exit':
        break
    else:
        root = float(value) ** (0.5)
        print(f"The square root of {value} is {root}")
"""

prompt = "A program that returns the square root of the entered number.\n"
prompt += "Enter a positive number "
prompt += "(type 'exit' to stop the program): "

while True:
    value = input(prompt)

    # exit condition
    if value.lower() == 'exit':
        break

    # remove '+' sign if it is the first character
    if value.startswith('+'):
        value = value[1:]

    # check if input is a number
    if not value.isdigit():
        print("Please enter a valid positive number!\n")
        continue

    value = int(value)

    # check if number is negative
    if value < 0:
        print("Please enter a positive number!\n")
        continue

    # calculate square root
    root = value ** 0.5
    print(f"The square root of {value} is {root}\n")