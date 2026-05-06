"""
03.05.2026
PYTHON LESSONS
Lesson_17_INPUT_and_WHILE
Otabek Nuraliyev
"""


"""
 The museum ticket price depends on the user's age:
Under 7 years old – 2000 so'm
From 7 to 18 – 3000 so'm
From 18 to 65 – 10000 so'm
Over 65 – free.
Write a while loop so that the program asks for the user's age and prints 
the ticket price. When the user types "exit" or "quit," the program should 
stop (check both conditions)
"""

while True:
    age_input = input("Enter your age >>> ")
    if age_input.lower()=="exit" or age_input.lower()=="quit":
        break
    
    if not age_input.isdigit():
        print("Please enter a valid number >>> ")
        continue
    
    age = int(age_input)
    
    if age<7:
        print("Ticket price: 2000 so'm")
    elif 7<=age<18:
        print("Ticket price: 3000 so'm")
    elif 18<=age<65:
        print("Ticket price: 10 000 so'm")
    elif age>=65:
        print("Ticket price: Free")