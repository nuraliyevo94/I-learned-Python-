"""
03.05.2026
PYTHON LESSONS
Lesson_17_INPUT_and_WHILE
Otabek Nuraliyev
"""
# break example
print("We will calculate the square of a number")

prompt = "Enter a number (type 'exit' to stop the program) >>> "

while True:
    value = input(prompt)

    if value.lower() == "exit":
        break  # stop the loop

    try:
        print(float(value) ** 2)
    except ValueError:
        print("Please enter a valid number!")

print("Program finished")