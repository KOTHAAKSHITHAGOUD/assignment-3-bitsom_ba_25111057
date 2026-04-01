# -------------------------------
# TASK 1 — DATA PARSING & CLEANING
# -------------------------------

raw_students = [
    {"name": "  ayesha SHARMA  ", "roll": "101", "marks_str": "88, 72, 95, 60, 78"},
    {"name": "ROHIT verma",       "roll": "102", "marks_str": "55, 68, 49, 72, 61"},
    {"name": "  Priya Nair  ",    "roll": "103", "marks_str": "91, 85, 88, 94, 79"},
    {"name": "karan MEHTA",       "roll": "104", "marks_str": "40, 55, 38, 62, 50"},
    {"name": " Sneha pillai ",    "roll": "105", "marks_str": "75, 80, 70, 68, 85"},
]

for student in raw_students:

    # Clean name (remove spaces + Title Case)
    clean_name = student["name"].strip().title()

    # Convert roll to integer
    roll = int(student["roll"])

    # Convert marks string to list of integers
    marks = []
    marks_list = student["marks_str"].split(", ")
    for m in marks_list:
        marks.append(int(m))

    # Validate name (only alphabets in each word)
    is_valid = True
    for word in clean_name.split():
        if not word.isalpha():
            is_valid = False

    # Print validation result
    if is_valid:
        print("Valid name")
    else:
        print("Invalid name")

    # Print profile card
    print("=" * 32)
    print(f"Student : {clean_name}")
    print(f"Roll No : {roll}")
    print(f"Marks   : {marks}")
    print("=" * 32)

    # Special condition for roll number 103
    if roll == 103:
        print(clean_name.upper())
        print(clean_name.lower())