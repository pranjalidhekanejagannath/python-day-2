# INTERVIW QUESTIONS 

1. What is dynamic typing?

Dynamic typing means you do not need to declare the data type of a variable in advance.

Python automatically determines the type at runtime and allows reassignment to a different type.

Example:

x = 10        # int

x = 10.5      # float

x = "Python"  # string

✔ Same variable, different data types

✔ Type is decided during execution

2. Difference between int and float

<img width="325" height="143" alt="image" src="https://github.com/user-attachments/assets/67591310-9840-411e-880b-400ba51246b4" />




3. Why is type conversion required?

Type conversion is required when:

1 User input is always received as a string

2 Arithmetic operations need numeric data

3 Combining different data types causes errors

Example:

age = input("Enter age: ")   # string

age = int(age)               # converted to int

Without conversion, Python cannot perform numeric calculations.


4. What happens if conversion fails?

If type conversion fails, Python raises a ValueError.

Example:

int("abc")

❌ Error:

ValueError: invalid literal for int()

To prevent program crashes, we use try-except blocks:

try:

    num = int("abc")

except ValueError:

    print("Invalid input")

    
✔ Program continues safely

✔ Handles unexpected input

5. How does Python store variables in memory?

Python variables:

Do not store values directly

Store references to objects in memory

Process:

Value is created in memory

Variable name points to that memory location

Multiple variables can reference the same object

Example:

a = 10

b = a

✔ Both a and b point to the same object 10

✔ Memory is managed automatically (Garbage Collection)


# OUTPUT 

<img width="434" height="279" alt="image" src="https://github.com/user-attachments/assets/29075e00-5bf8-4e71-9ee7-d131200b8321" />

