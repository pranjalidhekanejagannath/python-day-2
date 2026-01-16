# datatypes_demo.py
# This script demonstrates Python data types, type casting, arithmetic operations,
# error handling, string concatenation, and dynamic typing.

# 1 & 2. Declare variables of different data types
age = 21                  # int
salary = 45000.75         # float
name = "Pranjali"         # string
is_student = True         # boolean

# 3. Print the type of each variable using type()
print("Type of age:", type(age))
print("Type of salary:", type(salary))
print("Type of name:", type(name))
print("Type of is_student:", type(is_student))

print("-" * 40)

# 4. Perform arithmetic operations using numeric variables
total = age + 5           # addition
difference = salary - 5000
product = age * 2
division = salary / 2

print("Addition:", total)
print("Subtraction:", difference)
print("Multiplication:", product)
print("Division:", division)

print("-" * 40)

# 5 & 6. Convert string input to integer and float using type casting
# and handle invalid input using basic error handling

try:
    # Taking user input as string (input() always returns string)
    user_age = input("Enter your age: ")
    user_salary = input("Enter your salary: ")

    # Converting string input to integer
    user_age_int = int(user_age)     # string → int

    # Converting string input to float
    user_salary_float = float(user_salary)  # string → float

    print("Converted age:", user_age_int)
    print("Converted salary:", user_salary_float)

except ValueError:
    # This block runs if conversion fails (invalid input)
    print("Error: Please enter valid numeric values only.")

print("-" * 40)

# 7. Concatenate strings and numbers properly
# Numbers must be converted to string before concatenation

print("My name is " + name + " and my age is " + str(age))

print("-" * 40)

# 8. Demonstrate dynamic typing by reassigning variable values
value = 10                # int
print("Value:", value, "| Type:", type(value))

value = 10.5              # float
print("Value:", value, "| Type:", type(value))

value = "Python"          # string
print("Value:", value, "| Type:", type(value))

value = False             # boolean
print("Value:", value, "| Type:", type(value))

# 9. Clear comments are added above each conversion and concept explanation
