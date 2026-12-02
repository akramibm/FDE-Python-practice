# 1.3 Python function : With parmeter and return value
# Accept input argument from the function call
# Return keyword give result
# This retrun keyword we can pass input to another function also if required

#function with parameter and return value means accepting arguments from the function call and returning a value

def add(a,b):
    Total=a+b
    return Total
sum=add(10,20)
print("Sum is:",sum)

def cal_bill(price,quantity,discount):
    total= price * quantity
    print("Total bill amount is:",total)
    discount_amount= total * discount / 100
    print("Discount amount is:",discount_amount)
    final_amount = total - discount_amount
    #print("Final bill amount is:",final_amount)
    return(final_amount)

bill=cal_bill(2000,7,10)
print("Final bill amount is:",bill)

#example to return muitple values from a function
def cal_bill(price,quantity,discount):
    total= price * quantity
    discount_amount= total * discount / 100
    final_amount = total - discount_amount
    return(total, discount_amount, final_amount)

bill=cal_bill(2000,7,10)
print("Total bill amount is:",bill[0]) #total bill amount is: 14000 bill[0] is used to access the first value returned by the function, which is the total bill amount.
print("Discount amount is:",bill[1]) #discount amount is: 1400.0 bill[1] is used to access the second value returned by the function, which is the discount amount.
print("Final bill amount is:",bill[2]) #final bill amount is: 12600.0 bill[2] is used to access the third value returned by the function, which is the final bill amount.
print("Total bill amount is:",bill[0],"\nDiscount amount is:",bill[1],"\nFinal bill amount is:",bill[2])

# Function parameter with keyword arguments
# allow argument to parmeter any order without affecting result
# Positional Arguments
# Keyword Arguments
# Default Arguments
# Variable-length Arguments (*args)
# Keyword-only Arguments
# Variable-length Keyword Arguments (**kwargs)

#positional arguments are the most common type of arguments in Python functions. They are passed to the function in the order in which they are defined in the function signature. The number and order of positional arguments must match the number and order of parameters in the function definition.

def greet(name, age):
    print(f"Hello {name}, you are {age} years old.")

greet("Alice", 25) # Output: Hello Alice you are 25 years old.

greet("Bob", 30) # Output: Hello Bob you are 30 years old.

def subtract(a, b):
    return a - b

sub=subtract(5,23)
print("Subtraction is:",sub) # Output: Subtraction is: -18

def student_info(name, age, course):
    print(f"Name: {name}, Age: {age}, Course: {course}")

student_info("John", 20, "Computer Science") # Output: Name: John, Age: 20, Course: Computer Science    
student_info("Alice", 22, "FDE") # Output: Name: Alice, Age: 22, Course: FDE
student_info("Bob", 25, "Physics") # Output: Name: Bob, Age: 25, Course: Physics


#keyword arguments are a way to pass arguments to a function by explicitly specifying the parameter names along with their corresponding values. This allows you to provide arguments in any order, as long as you specify the parameter names.

def student_info(name, age, course):
    print(f"Name: {name}, Age: {age}, Course: {course}")

student_info(age=20, name="John", course="Computer Science") # Output: Name: John, Age: 20, Course: Computer Science
student_info(course="FDE", name="Alice", age=22) # Output: Name
student_info(course="Physics", age=25, name="Bob") # Output: Name: Bob, Age: 25, Course: Physics

def cal_bill(price, quantity, discount):
    total = price * quantity
    discount_amount = total * discount / 100
    final_amount = total - discount_amount
    return total, discount_amount, final_amount

bill = cal_bill(price=2000, quantity=3, discount=20)
print("Total bill amount is:", bill[0]) # Output: Total bill amount is: 14000
print("Discount amount is:", bill[1]) # Output: Discount amount is: 140     
print("Final ammount is:" , bill[2])


#Example Multifunction methods 
def add_first_function(a, b):
    return a + b
result1 = add_first_function(3, 2)

def mul_second_function(number):
    return number * 2
result2= mul_second_function(result1)

def devide_third_function(number):
    return number / 3
result3= devide_third_function(result2)

final_result = result3
print("Final result is:", final_result) # Output: Final result is: 3.3333333333333335

#1.3 Default arguments means that if the caller of the function does not provide a value for a parameter, the function will use the default value specified in the function definition. This allows for more flexible function calls and can help reduce the number of required arguments.

#Default arguments are used when the caller does not provide a value for that parameter.

#example of default arguments

def student_info(name,age=25,course="FDE"):
    print(name)
    print(age)
    print(course)

student_info("John") # Output: John 25 FDE
student_info("Alice", 22) # Output: Alice 22 FDE
student_info("Bob", 25, "Physics") # Output: Bob 25 Physics

# 1.4
# *args (variable-length positional arguments)

#*args is a special syntax in Python that allows a function to accept a variable number of positional arguments. It is used when you want to pass a varying number of arguments to a function, and it collects those arguments into a tuple.
#example of *args

def sum_numbers(*args):
    total = 0
    for num in args:
        total += num
    return total

print(sum_numbers(1, 2, 3, 4, 5)) # Output: 15
# IMPORTANT RULES:

# 1. Normal parameters can come before *args.
# 2. Parameters after *args become keyword-only.
# 3. Keyword-only parameters can be swapped.
# 4. **kwargs must always be the last parameter.
# 5. No parameter can be placed after **kwargs.
# order
# 1. Normal parameters → name
# 2. *args → *names --> Multiple positional values -->tuples
# 3. Keyword-only parameters → details
# 4. **kwargs → **marks --> Multiple keyword values --> Dicitionery fromat always
# *name → collect multiple names into a tuple.
# details → accept one additional value.
# **marks → collect multiple keyword arguments into a dictionary

# 1.4.1 Variable-Length Positional Arguments (*args)
# allow a function to accept any number of positional arguments without defining each parameter separately.

def student(*names):
     print(names)

student("John", "Alice", "Bob" , "Akram" ,"khan" ,"Afridi") # Output: ('John', 'Alice', 'Bob', 'Akram', 'khan', 'Afridi')



# Keyword-only parameters
# **kwargs (variable-length keyword arguments)

#1.4.2 Keyword-Only Arguments
#Keyword-only arguments are the arguments that must be passed using their parameter names when calling a function. We cannot pass them using positional values.

def student_info(name, age, course, **marks):
    print(f"Name: {name}, Age: {age}, Course: {course}")
    print("Marks:", marks)


student_info("John", 25, "FDE", math=90, science=85) # Output: Name: John, Age: 25, Course: FDE
                                                     #         Marks: {'math': 90, 'science': 85}

def function(a, *, b, c):
    pass

# | Parameter | How can we pass values? | Example |
# |---|---|---|
# | `a` | Position or keyword | `10` or `a=10` |
# | `b` | Only keyword | `b=20` |
# | `c` | Only keyword | `c=30` |

def employee(name, *, salary, city):
    print(name)
    print(salary)
    print(city)

employee("Veera", salary=50000, city="Hyderabad")
#employee("Khan", 10000, city="Bangalore") # This will raise a TypeError because salary is a keyword-only argument and cannot be passed positionally.

# 1.4.3 Variable-Length Keyword Arguments (**kwargs)
# allow a function to accept any number of keyword arguments without defining each parameter separately.
# **kwargs collects multiple keyword arguments into a dictionary.
# The name kwargs is just a convention. We can use any valid name after **

#example of **kwargs

def student_info(name, age, course, **marks):
    print(f"Name: {name}, Age: {age}, Course: {course}")
    print("Marks:", marks)  

student_info("John", 25, "FDE", math=90, science=85, english=95) # Output: Name: John, Age: 25, Course: FDE
                                                     #         Marks: {'math': 90, 'science': 85, 'english': 95}
def student_info(**details):
    print(details)

student_info(name="John", age=25, city="Bangalore") # Output: {'name': 'John', 'age': 25, 'course': 'FDE', 'math': 90, 'science': 85}

def student (name,  *marks, **details):
    print(name)
    print(marks)
    print(details)
student("veera", 
        80,
        90,
        100,
        city = "hyd",
         course= "fde"
       )
#*marks = collect many values in tuple
#**details = collect many values in dictionary

def student(*name, details, **marks):
    print(name)
    print(marks)
    print(details)

student(
    "veera",
    "rishabh",
    details="hyd",
    physics=80,
    chemistry=90,
    age=30
)

# Write a Python function to manage student registration using different types of function parameters.

# Requirements:

# Every student must provide one roll number.
# A student can select multiple subjects (e.g., Python, AWS, Azure).
# The student must provide their city.
# The student can provide additional details such as name, age, course, height, etc.
# Display all the student information.

def register_student(roll_number, *subjects, city, **additional_details):
    print(f"Roll Number: {roll_number}")
    print(f"City: {city}")
    print("Subjects:", subjects)
    print("Additional Details:", additional_details)

register_student(
    101,
    "Python",
    "AWS",
    "Azure",
    city="Bangalore",
    name="John Doe",
    age=20,
    course="Computer Science",
    height=5.9
)

# 1. rollno – Normal Parameter

# Accepts one value (positional or keyword).
# 2. *subjects – Variable-Length Positional Arguments

# Accepts multiple positional values and collects them into a tuple.
# 3. city – Keyword-Only Parameter

# Accepts one value using its parameter name.
# 4. **details – Variable-Length Keyword Arguments

# Accepts multiple keyword values and collects them into a dictionary.

## 2. Swap rollno and *subjects (valid)
def register_student(*subjects, roll_number, city, **additional_details):
    print(f"Roll Number: {roll_number}")
    print(f"City: {city}")
    print("Subjects:", subjects)
    print("Additional Details:", additional_details)

register_student(
    "Python",
    "AWS",
    "Azure",
    roll_number=101,
    city="Bangalore",
    name="John Doe",
    age=20,
    course="Computer Science",
    height=5.9
)

## 3. Move city before *subjects (valid)
def register_student(roll_number, city, *subjects, **additional_details):
    print(f"Roll Number: {roll_number}")
    print(f"City: {city}")
    print("Subjects:", subjects)
    print("Additional Details:", additional_details)

register_student(
    101,
    "Bangalore",
    "Python",
    "AWS",
    "Azure",
    name="John Doe",
    age=20,
    course="Computer Science",
    height=5.9
)

## 4. Swap rollno and city after *subjects (valid)
def register_student(*subjects, roll_number, city, **additional_details):
    print(f"Roll Number: {roll_number}")
    print(f"City: {city}")
    print("Subjects:", subjects)
    print("Additional Details:", additional_details)

register_student(
    "Python",
    "AWS",
    "Azure",
    roll_number=101,
    city="Bangalore",
    name="John Doe",
    age=20,
    course="Computer Science",
    height=5.9
)

## 5 Move **additional_details before city (invalid)
# def register_student(roll_number, *subjects, **additional_details, city): #city is a keyword-only parameter and must come after **additional_details. This will raise a SyntaxError.
#     print(f"Roll Number: {roll_number}")
#     print(f"City: {city}")
#     print("Subjects:", subjects)
#     print("Additional Details:", additional_details)

# register_student(
#     101,
#     "Python",
#     "AWS",
#     "Azure",
#     name="John Doe",
#     age=20,
#     course="Computer Science",
#     height=5.9,
#     city="Bangalore"
# )
