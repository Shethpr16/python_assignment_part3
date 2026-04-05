# =========================================================
# Part 3: File I/O, APIs & Exception Handling
#
# This program demonstrates:
# 1. Writing data to a file
# 2. Reading data from a file
# 3. Handling errors using try-except blocks
# 4. Working with API-like (dictionary) data
# =========================================================


# -------------------------------
# Step 1: Data to write into file
# -------------------------------
# A list containing Python topics to save in a file
python_topics = [
    "Python Basics",
    "Variables and Data Types",
    "Loops and Conditionals",
    "Functions",
    "File Handling",
    "Exception Handling"
]


# -------------------------------
# Step 2: Write data to a text file
# -------------------------------
# Using 'with' ensures the file is automatically closed
try:
    with open("python_notes.txt", "w") as file:
        for topic in python_topics:
            file.write(topic + "\n")

    print("python_notes.txt created and written successfully.")

except Exception as error:
    # This will catch unexpected errors while writing
    print("Error while writing to file:", error)


# -------------------------------
# Step 3: Read data from the file
# -------------------------------
# Reading the file contents safely
print("\nReading contents of python_notes.txt:")

try:
    with open("python_notes.txt", "r") as file:
        file_content = file.read()
        print(file_content)

except FileNotFoundError:
    # Handles the case when the file does not exist
    print("python_notes.txt file not found.")

except Exception as error:
    # Handles any other unexpected error
    print("Unexpected error:", error)


# -------------------------------
# Step 4: Simulated API-style data
# -------------------------------
# Dictionary simulating an API response
api_response = {
    "status": "success",
    "language": "Python",
    "version": "3.x",
    "purpose": "Learning File Handling"
}

print("\nSimulated API Data:")
for key, value in api_response.items():
    print(f"{key}: {value}")