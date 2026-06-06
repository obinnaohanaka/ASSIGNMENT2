# 2. **Kwargs
# kwargs stands for keyword arguments.
# The ** tells Python to collect all extra keyword arguments into a dictionary.

# Example 1: Student Information

# def student_info(**kwargs):
#     print(kwargs)


# student_info(
#     name="Obinna",
#     age=18,
#     course="Backend"
# )

# Example 2: Loop gthrough keyword Arguments

# def profile(**kwargs):

#     for key, value in kwargs.items():
#         print(f"{key}: {value}")


# profile(
#     name="Obinna",
#     age=18,
#     city="Lagos",
#     course="Backend"
# )

# Example 3: Product details

# def product(**kwargs):
#     for key, value in kwargs.items():
#         print(key, "=", value)


# product(
#     name="Sneakers",
#     price=25000,
#     quantity=3
# )