#write to file
with open('data.txt', 'w') as file:
    file.write("It's my first file\n")
    file.write("I wrote this file using Python\n")
#read from file
with open("data.txt", 'r') as file:
    content = file.read()
    print(content)