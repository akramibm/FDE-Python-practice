#Python Exception Handling means    
#example 

# a= 10
# b= 0
# print (a/b)

#ZeroDivisionError: division by zero

try:
    a=10
    b=0
    print(a/b)
except:
    print("Cannot devide  by zero")

try:
    a=10
    b=0
    print(a/b)
except Exception as e:
    print(e)  # e is varible that store exception object (error information )


count = 1
while count <=3:
    try:
        a = 10
        b = 1
        print(a/b)
        count += 1
    except Exception as e :
        print(e)


try:
    a = 10
    b = 0
    print (a/b)
except:
    print("cannot devide by zero")
finally:
    print("execution completed")

age =19
if age < 18:
    raise ValueError("age must be 18 or above")
print("elgibile to vote")
#raise ---> manually generate exception
#value error ---> Predefined exception 
# age must be 18 or above --> custom error message 


try:
    a= int(input("enter number for a :"))
    b= int(input("enter number for b :"))
    result = a/b
    print(result)
except ZeroDivisionError:
    print("cannot divide by zero")
except ValueError:
    print("please enter correct number only")
except TypeError:
    print("invalide data type")
except Exception as e:
    print("unexpected error:", e)

try:
    a= int(input("enter number for a-->"))
    b= int(input("enter number for b-->"))
    print(a/b)

except (ValueError,ZeroDivisionError) as e:
    print("please enter correct number only", e)
else:
    print("else excecution")
finally:
    print("program exceution completed")