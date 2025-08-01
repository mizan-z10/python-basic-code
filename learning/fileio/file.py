# -------------------------------
# FILE HANDLING IN PYTHON (READ MODE)
# -------------------------------

# ✅ Opening a File
# Use open() function to open a file.
# Syntax: open("filepath", "mode")
# Mode can be: "r" (read), "w" (write), "a" (append), etc.

# Open the file in read mode
f = open("learning/fileio/2file.txt", "r")  # NOTE: remove space from filename

# ✅ Reading File Content
text = f.read()  # Reads the entire content of the file

# ✅ Displaying the Content
print(text)  # Prints what was read from the file

# ✅ Closing the File
f.close()  # Always close the file after using it
        