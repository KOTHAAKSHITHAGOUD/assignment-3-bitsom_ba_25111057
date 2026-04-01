# -------------------------------
# TASK 4 — STRING MANIPULATION
# -------------------------------

essay = "  python is a versatile language. it supports object oriented, functional, and procedural programming. python is widely used in data science and machine learning.  "

# Step 1: Strip whitespace
clean_essay = essay.strip()
print("Step 1 - Clean Essay:")
print(clean_essay)

print()
# Step 2: Title Case
title_essay = clean_essay.title()
print("Step 2 - Title Case:")
print(title_essay)

print()
# Step 3: Count 'python'
count_python = clean_essay.count("python")
print("Step 3 - Count of 'python':", count_python)

print()
# Step 4: Replace 'python'
replaced_essay = clean_essay.replace("python", "Python 🐍")
print("Step 4 - Replace 'python':")
print(replaced_essay)

print()
# Step 5: Split into sentences
sentences = clean_essay.split(". ")
print("Step 5 - Sentences List:")
print(sentences)

print()
# Step 6: Print numbered sentences
print("Step 6 - Numbered Sentences:")
for i, sentence in enumerate(sentences, start=1):
    if not sentence.endswith("."):
        sentence += "."
    print(f"{i}. {sentence}")