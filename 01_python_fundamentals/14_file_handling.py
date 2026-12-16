# ==========================================
# PYTHON FILE HANDLING
# ==========================================

# 1. Writing to a File
with open("sample.txt", "w") as file:
    file.write("Hello Python!\n")
    file.write("Learning File Handling.")


# 2. Reading a File
with open("sample.txt", "r") as file:
    content = file.read()

print(content)


# 3. Reading One Line
with open("sample.txt", "r") as file:
    print(file.readline())


# 4. Reading All Lines
with open("sample.txt", "r") as file:
    lines = file.readlines()

print(lines)


# 5. Appending to a File
with open("sample.txt", "a") as file:
    file.write("\nNew line added.")


# 6. Reading Using a Loop
with open("sample.txt", "r") as file:
    for line in file:
        print(line.strip())


# 7. File Modes
# r = Read
# w = Write (overwrites existing content)
# a = Append
# x = Create (fails if file already exists)
# b = Binary mode
# t = Text mode (default)


# 8. Writing Multiple Lines
lines = ["Python\n", "Machine Learning\n", "Artificial Intelligence\n"]

with open("topics.txt", "w") as file:
    file.writelines(lines)


# 9. Checking Whether a File Exists
from pathlib import Path

file_path = Path("sample.txt")

print("Exists:", file_path.exists())


# 10. File Information
if file_path.exists():
    print("File name:", file_path.name)
    print("File size:", file_path.stat().st_size)


# 11. Absolute Path
print("Absolute path:", file_path.resolve())


# 12. Working with Directories
directory = Path("python_files")

directory.mkdir(exist_ok=True)

print("Directory created:", directory.exists())


# 13. Reading Binary Files
with open("sample.txt", "rb") as file:
    binary_content = file.read()

print(binary_content)


# 14. Deleting a File
# Uncomment only when you want to delete the file.

# file_path.unlink()
