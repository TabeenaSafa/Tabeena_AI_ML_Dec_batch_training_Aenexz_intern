# Tabeena AI/ML Dec Batch Training — Aenexz Intern

## Python Programming Assignment 01

### Solutions

- [Q1.py](Q1.py) — Username Validation System
- [Q2.py](Q2.py) — Student Marks Analysis
- [Q3.py](Q3.py) — Online Shopping Discount Eligibility

---

## Assignment questions 1

### PYTHON PROGRAMMING ASSIGNMENT

Assignment 01 | Fundamentals of Python Programming

**Objective:** Apply Python data types, string operations, Boolean logic, comparison operators, conditional statements, lists and tuples to solve practical programming problems. Focus on correct logic, meaningful variable names and handling different input values.

### Problem Statements

#### Question 1 · String Processing and Conditions

**Username Validation System**

A website needs a basic username validation program. The program should accept a username from the user and evaluate it according to the following rules:

- The username must contain at least 5 characters.
- The username must not contain only spaces.
- The username must not be equal to "admin", ignoring uppercase and lowercase differences.

**Tasks:**

1. Accept a username using `input()`.
2. Use appropriate string operations and comparison operators to evaluate the rules.
3. Use conditional statements to print whether the username is valid or invalid.
4. Display a meaningful reason when the username is rejected.

**Test your program with:** `"Anjali123"`, `"abc"`, `"   "`, and `"ADMIN"`.

#### Question 2 · Lists, Tuples and Data Types

**Student Marks Analysis**

A teacher stores the marks of five students in a Python list. The same marks must also be represented as a tuple for comparison.

**Tasks:**

1. Create a list containing five student marks and convert it into a tuple.
2. Display both collections and their data types.
3. Find and display the highest and lowest marks using appropriate built-in operations.
4. Count how many students scored at least 40 marks.
5. Check whether all marks are within the valid range of 0 to 100 and display the Boolean result.
6. Try changing one element in the list and one element in the tuple. Observe the difference in behaviour. Explain your observation in a comment.

**Use this sample data:** `[78, 35, 92, 40, 61]`

**Note:** Do not use loops or functions for this assignment; focus on the concepts covered in class.

#### Question 3 · Boolean Logic and Conditions

**Online Shopping Discount Eligibility**

An online shopping platform offers discounts based on the order amount and customer membership.

Apply the following business rules:

- Orders of ₹5,000 or more qualify for a 15% discount.
- Members qualify for a 10% discount when the order amount is ₹2,000 or more but less than ₹5,000.
- All other orders receive no discount.
- Orders below ₹0 or above ₹1,00,000 are invalid.

**Tasks:**

1. Accept the order amount and membership status ("yes" or "no") from the user.
2. Use string operations to handle membership input without case sensitivity.
3. Use comparison operators and Boolean expressions to validate the order amount.
4. Use conditional statements to determine the applicable discount percentage.
5. Display the original amount, discount amount, final payable amount, and eligibility status.

**Test scenarios:**

- Order amount ₹6,000; membership: no
- Order amount ₹3,000; membership: yes
- Order amount ₹1,500; membership: no
- Order amount ₹1,00,001; membership: yes

### Submission Guidelines

1. Create exactly three separate Python files: **Q1.py, Q2.py and Q3.py**.
2. Each file must contain the complete solution to its corresponding question.
3. Test your code using all the provided test cases wherever applicable.
4. Use meaningful variable names, proper indentation and comments to explain important logic.
5. Upload all three `.py` files through the Google Form shared by the instructor.

**Important:** Submit your own work. Do not submit screenshots in place of Python files. Only use the concepts taught in class.

Think logically. Test thoroughly. Write clean code.
