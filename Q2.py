# Question 2: Student Marks Analysis

# Create a list of five student marks
marks_list = [78, 35, 92, 40, 61]

# Convert the list into a tuple
marks_tuple = tuple(marks_list)

# Display both collections and their data types
print("Marks list:", marks_list)
print("Type of marks list:", type(marks_list))
print("Marks tuple:", marks_tuple)
print("Type of marks tuple:", type(marks_tuple))

# Find the highest and lowest marks
print("Highest mark:", max(marks_list))
print("Lowest mark:", min(marks_list))

# Count students who scored at least 40 marks
# True is treated as 1 and False is treated as 0 when added
students_scored_at_least_40 = (
    (marks_list[0] >= 40)
    + (marks_list[1] >= 40)
    + (marks_list[2] >= 40)
    + (marks_list[3] >= 40)
    + (marks_list[4] >= 40)
)
print("Students who scored at least 40 marks:", students_scored_at_least_40)

# Check whether all marks are between 0 and 100
all_marks_are_valid = (
    (0 <= marks_list[0] <= 100)
    and (0 <= marks_list[1] <= 100)
    and (0 <= marks_list[2] <= 100)
    and (0 <= marks_list[3] <= 100)
    and (0 <= marks_list[4] <= 100)
)
print("All marks are within 0 to 100:", all_marks_are_valid)

# Try changing one element in the list
marks_list[0] = 80
print("Marks list after changing the first element:", marks_list)

# Trying to change one element in the tuple:
# marks_tuple[0] = 80
#
# Observation: The list element can be changed because a list is mutable.
# The tuple element cannot be changed because a tuple is immutable.
# Removing the comment from the tuple line above gives a TypeError.
