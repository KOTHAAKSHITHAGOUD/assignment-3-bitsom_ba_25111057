# -------------------------------
# TASK 2 — MARKS ANALYSIS
# -------------------------------

student_name = "Ayesha Sharma"
subjects     = ["Math", "Physics", "CS", "English", "Chemistry"]
marks        = [88, 72, 95, 60, 78]

print(f"\nStudent: {student_name}\n")

# 🔹 Part 1: Print subject, marks, and grade
for i in range(len(subjects)):
    subject = subjects[i]
    mark = marks[i]

    # Grade logic
    if 90 <= mark <= 100:
        grade = "A+"
    elif 80 <= mark <= 89:
        grade = "A"
    elif 70 <= mark <= 79:
        grade = "B"
    elif 60 <= mark <= 69:
        grade = "C"
    else:
        grade = "F"

    print(f"{subject} : {mark} → {grade}")

# 🔹 Part 2: Calculations
total = sum(marks)
average = round(total / len(marks), 2)

# Highest & Lowest
max_mark = max(marks)
min_mark = min(marks)

max_index = marks.index(max_mark)
min_index = marks.index(min_mark)

highest_subject = subjects[max_index]
lowest_subject = subjects[min_index]

print("\nSummary:")
print(f"Total Marks: {total}")
print(f"Average Marks: {average}")
print(f"Highest: {highest_subject} ({max_mark})")
print(f"Lowest: {lowest_subject} ({min_mark})")

# 🔹 Part 3: While loop for adding new subjects
new_count = 0

while True:
    subject_input = input("\nEnter subject name (or type 'done' to stop): ")

    if subject_input.lower() == "done":
        break

    marks_input = input("Enter marks (0-100): ")

    # Validate marks input
    if not marks_input.isdigit():
        print("⚠️ Invalid input! Please enter a number.")
        continue

    marks_value = int(marks_input)

    if marks_value < 0 or marks_value > 100:
        print("⚠️ Marks should be between 0 and 100.")
        continue

    # Add valid data
    subjects.append(subject_input)
    marks.append(marks_value)
    new_count += 1

# 🔹 Final updated average
updated_avg = round(sum(marks) / len(marks), 2)

print("\nUpdated Summary:")
print(f"New subjects added: {new_count}")
print(f"Updated Average: {updated_avg}")