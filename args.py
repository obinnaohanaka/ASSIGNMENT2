# 1. *Args 
#  args stands for arguments.

# The * tells Python to collect all extra positional arguments into a tuple.

# Example 1: Accept Any Number of Numbers

# def add_numbers(*args):
#     total = 0

#     for num in args:
#         total += num

#     return total


# print(add_numbers(10, 20))
# print(add_numbers(10, 20, 30))
# print(add_numbers(10, 20, 30, 40))

# Example 2: Print student Names

# def students(*args):
#     for name in args:
#         print(name)


# students("Obinna", "John", "Mary", "David")

# Example 3: Finding the largest Number

# def largest(*args):
#     max_num = args[0]

#     for num in args:
#         if num > max_num:
#             max_num = num

#     return max_num


# print(largest(5, 10, 15, 20, 25))




