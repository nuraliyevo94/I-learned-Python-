# write to file
with open("data2.txt", "w") as file:
    file.write("Hi, Python!\n")
    file.write("This is a simple text file.\n")

# read from file
with open("data2.txt", "r") as file:
    text = file.read()
    print("File contents:")
    print(text)