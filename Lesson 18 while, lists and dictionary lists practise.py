"""
07.05.2026
PYTHON LESSONS
Lesson_18_while_lists_dictionary
Otabek Nuraliyev
"""

print("We will save your friends' ages")
friends = {}
flag = True

while flag:
    name = input("Enter your friend's name >>> ").lower()
    age = input("Enter your friend's age >>> ")
    friends[name] = int(age)
    
    answer = input("Do you want to add more information? Yes/No >>> ").lower()
    if answer == "no":
        flag = False

for name, age in friends.items():
    print(f"{name.title()} is {age} years old")