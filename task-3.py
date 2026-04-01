# -------------------------------
# TASK 3 — CLASS PERFORMANCESS
# -------------------------------

class_data = [
    ("Ayesha Sharma",  [88, 72, 95, 60, 78]),
    ("Rohit Verma",    [55, 68, 49, 72, 61]),
    ("Priya Nair",     [91, 85, 88, 94, 79]),
    ("Karan Mehta",    [40, 55, 38, 62, 50]),
    ("Sneha Pillai",   [75, 80, 70, 68, 85]),
]

print("Name              | Average | Status")
print("----------------------------------------")

pass_count = 0
fail_count = 0

topper_name = ""
topper_avg = 0

total_avg_sum = 0

for name, marks in class_data:

    avg = round(sum(marks) / len(marks), 2)
    total_avg_sum += avg

    # Passed ot Failed
    if avg >= 60:
        status = "Pass"
        pass_count += 1
    else:
        status = "Fail"
        fail_count += 1

    # Topper check
    if avg > topper_avg:
        topper_avg = avg
        topper_name = name

    # Print formatted row
    print(f"{name:<18} | {avg:>6.2f}  | {status}")

# Class average
class_avg = round(total_avg_sum / len(class_data), 2)

print("\nSummary:")
print(f"Passed: {pass_count}")
print(f"Failed: {fail_count}")
print(f"Topper: {topper_name} ({topper_avg})")
print(f"Class Average: {class_avg}")