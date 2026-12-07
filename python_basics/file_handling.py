
# 1. Creating and Writing a File
# open() creates a file if it does not exist.
# "w" means write mode. It replaces existing content.

file = open("demo.txt", "w")
file.write("Hello Python\n")
file.write("Learning File Handling")
file.close()


# 2. Reading a File
# "r" means read mode.
# read() reads the complete file content.

file = open("demo.txt", "r")
data = file.read()
print(data)
file.close()


# 3. Reading a Specific Number of Characters
# read(5) reads only the first 5 characters.

file = open("demo.txt", "r")
print(file.read(5))
file.close()


# 4. Reading One Line
# readline() reads one line at a time.

file = open("demo.txt", "r")
print(file.readline())
print(file.readline())
file.close()


# 5. Reading All Lines
# readlines() returns all lines as a list.

file = open("demo.txt", "r")
lines = file.readlines()
print(lines)
file.close()


# 6. Appending Content
# "a" means append mode.
# It adds new content without deleting old content.

file = open("demo.txt", "a")
file.write("\nFile handling is easy")
file.close()


# 7. Using with Statement
# with automatically closes the file.
# It is recommended over manually calling close().

with open("demo.txt", "r") as file:
    print(file.read())


# 8. Writing Multiple Lines
# writelines() writes a collection of strings.
# Add \n when you want separate lines.

lines = ["Apple\n", "Banana\n", "Mango\n"]

with open("fruits.txt", "w") as file:
    file.writelines(lines)


# 9. File Pointer Position
# tell() returns the current file pointer position.
# seek() moves the pointer to a specified position.

with open("demo.txt", "r") as file:
    print(file.tell())
    print(file.read(5))
    print(file.tell())
    file.seek(0)
    print(file.read())


# 10. Checking Whether a File Exists
# os.path.exists() checks whether a file or folder exists.

import os

if os.path.exists("demo.txt"):
    print("File exists")
else:
    print("File does not exist")


# 11. Getting File Information
# getsize() returns the file size in bytes.
# getctime() returns creation time on Windows;
# on Unix-like systems, it returns metadata change time.

print(os.path.getsize("demo.txt"))


# 12. Renaming a File
# rename() changes the file name.

if os.path.exists("demo.txt"):
    os.rename("demo.txt", "new_demo.txt")


# 13. Deleting a File
# remove() deletes the specified file.
# Check existence before deleting.

if os.path.exists("new_demo.txt"):
    os.remove("new_demo.txt")
    print("File deleted")


# 14. Creating a Directory
# mkdir() creates a new folder.

if not os.path.exists("MyFolder"):
    os.mkdir("MyFolder")


# 15. Listing Files and Folders
# listdir() displays items inside a directory.

print(os.listdir("."))


# 16. Exception Handling in File Handling
# try-except prevents the program from crashing
# if the file is missing or inaccessible.

try:
    with open("sample.txt", "r") as file:
        print(file.read())
except FileNotFoundError:
    print("File not found")
except PermissionError:
    print("Permission denied")
finally:
    print("File operation completed")


# 17. Binary File Handling
# "wb" means write binary mode.
# "rb" means read binary mode.
# Binary mode is useful for images, audio and other binary files.

with open("data.bin", "wb") as file:
    file.write(b"Hello")

with open("data.bin", "rb") as file:
    print(file.read())


# 18. Exclusive Creation
# "x" creates a new file.
# It raises FileExistsError if the file already exists.

try:
    with open("newfile.txt", "x") as file:
        file.write("New file created")
except FileExistsError:
    print("File already exists")
