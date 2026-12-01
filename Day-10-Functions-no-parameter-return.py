# Functions is a block of code which only runs when it is called.
# Function is a reusable block of code

# 1.Built-in function
# 2.User defined function

# Built-in function defines the function which is already defined in python. For example print(), input(), len() etc.

#Built-in functions are predefined functions that are already available in Python. We can use them directly without creating or defining them ourselves.

#example of built-in function
print("Hello World") # print() is a built-in function which is used to print the

import builtins
print(dir(builtins)) # dir() is a built-in function which is used to get the list of all built-in functions in python.

#user defined function is a function which is defined by the user. For example def my_function(): print("Hello World") is a user defined function.

# User Defined functions
# User-defined functions are functions created by programmers using the def keyword to perform a specific task.

# 1.1 No Parameters No return Value
# 1.2 No Parameters with return value
# 1.3 With Para – No Return Value
# 1.4 Arguments – Return Value

#1.1 No Parameters No return Value
# A function that does not take any parameters and does not return any value is called a no parameter no return value function. It is used to perform a specific task without taking any input or returning any output.

#example of no parameter no return value function
def greet():
    print("Hello World")

greet()

def greet():
    print("Hello World")

res=greet()
print(res) # None is printed because the function does not return any value.

def add():
    a=10
    b=20
    Total=a+b
    print(" value of A is:",a)
    print(" value of B is:",b)
    print(" value of C is:",Total)

add() # 30 is printed because the function does not return any value.


def greet():
    print("Hello khan")
for i in range(1,4):
    print("iteration:",i)
    greet()


#1.2 No Parameters with return value 
# A function that does not take any parameters but returns a value is called a no parameter with return value function. It is used to perform a specific task and return a result without taking any input.

#example of no parameter with return value function
def add():
    a=10
    b=20
    c=30
    Total=a+b+c
    return Total

sum=add()
print("Sum is:",sum)




def income():
    annaul_income = 20000
    monthly_income =  annaul_income / 12
    return monthly_income
result =income()
print(result)



def get_age():
    age = 20
    return age

user_age = get_age()
if user_age >= 18:
    print("User is an adult.")
else:
    print("User is a minor.")


def caliculate_final():
    price = 1000
    discount = 10
    final_price = price -(price * discount / 100)
    return final_price
result = caliculate_final()
print("Final price after discount is:", result)

# without function
### first person salary ###
salary1 = 60000
monthly1 = salary1 / 12 
print(monthly1)

### second person salary ###
salary2 = 120000
monthly2 = salary2 / 12 
print(monthly2)

salary3 = 240000
monthly3 = salary3 / 12 
print(monthly3)

#with function
def calculate_monthly_salary(annual_salary):
    monthly_salary = annual_salary / 12
    return monthly_salary   
result1 = calculate_monthly_salary(60000)
result2 = calculate_monthly_salary(120000)
result3 = calculate_monthly_salary(240000)
print(result1)
print(result2)
print(result3)

## benifit 
# code reusability
# can be used anywhere
# Less steps 
# Decrease code length 
# maintenance is easy in large project
# code optimization
# easier debugging and testing
