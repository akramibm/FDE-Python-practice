# python lambda function means  
# lambda fucntion is small anonymous fucntion (a function without formal name)

#syntax lambda function
#lambda arguments : expression 

#example of normal function

#noraml function
def add (a, b):
    return (a+b)
result = add(10, 20)
print (result)

#Lambda function

add = lambda a, b: a+b #here a, b are parameter , a+b is expression
result=add(10, 50) # arguments 10, 50
print (result)

#add variable name to stire the lambda fucntion
#lambda is keyword creating anonymous function
#a,b are parameter 
#a+b is expression

#Note: for lambda not required any return keyword becuase lambda automatically resturen expresisoin result 

khan = lambda x : x * x
print(khan(5))

check = lambda x:  "even" if x % 2 == 0 else "odd"
print(check(10))
print(check(7))

# lambda function

check = lambda x : "positive" if x >0 ==0  else "neagtive"
print(check(-7))
print(check(10))

#eval eval
#built in function take string and evaluates expression

num = eval(input("enter number: "))
if num>10:
    print ("number is greater than 10")
else:
    print("numebr is less than 10")

# Walrus Opeartors
# walrus opeartor := is used to value to variable use same variabel i same expresison

#without walrus operator 
numbers = [10,20,30,40,50]
count = len(numbers)
if count > 3 :
    print (count)



#with walrus operator
numbers = [10,20,30,40]

if (count:= len(numbers))> 3:
    print (count)


if (num := eval(input("enter number : ")))>10:
        print ("number is greater than 10")
else:
       print("numebr is less than 10")   



check = lambda x:x > 10
if check(num := eval(input("enter number "))):
    print ("number is greater than 10")
else:
    print("numebr is less than 10")


def veera(x):
    a=x*2
    b=x/2
    c=a+b
    return c
print(veera(5))

### multi statements , multi assignemnt statement such as a= , b= explicty return 

# 

veera = lambda x: (x*2) + (x/2)
print(veera(5))


# Normal function:
# Normal function --> def 
# Normal fucntion --> function name mandatory 
# explicy return keyword

# lamda: anonymous 
# multi asisgnment statement not allowed
# automatically return expresison 
# one expresison only 
# arguments that you are passing goes into expression