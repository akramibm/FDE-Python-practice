# String Immutability
# String cannot be modified once we declared

#string immutability means ou cannot modify the existing string after it is created 

word ="PYTHON"
#word[0]="J"
print(word)

new_word = "J" + word[1:] # we are con
old_word = word
print(f"Old Word : {old_word}")
print(f"New Word : {new_word}")


# join 

words = ["python", "is", "easy"]
sentence = " ".join(words)
print(words)
print(sentence)

#date example with split

date = "30-09-1987"
parts =date.split("-")
print(parts)

#List is mutable data structure 
#List defination: List is a collection of items which are ordered and changeable. Allows duplicate members.
# characterstics index, slicing, mutable,

#Example of list mutability
fruits = ["apple", "banana", "cherry","mango","orange"]
print(fruits)

print(fruits[4])

fruits[0] = "grapes"
print(fruits)

print(fruits[1:4])
#output: ['banana', 'cherry', 'mango']

#Mutable - add, update , remove , insert , extend, sort

# Update method is used to update an item in the list

fruits=["grapes", "banana", "cherry","mango","orange"]
fruits[1] = "kiwi"
print(fruits)

#append method is used to add an item to the end of the list and it takes a single argument, which is the item to be added to the list.
fruits=["grapes", "banana", "cherry","mango","orange"]
fruits.append(["apple","pineapple"])
print(fruits)

#extend method is used to add multiple items to the end of the list
#different from append method, append adds a single item to the end of the list, while extend adds multiple items to the end of the list. and 

fruits=["grapes", "banana", "cherry","mango","orange"]
fruits.extend(["kiwi", "papaya"])
print(fruits)

# insert method is used to add an item at a specific index in the list
fruits=["grapes", "banana", "cherry","mango","orange"]  
fruits[4]="apple"
print(fruits)


#example 2 of insert method is used to add an item at a specific index in the list
fruits=["grapes", "banana", "cherry","mango","orange"]
fruits.insert(2, "kiwi")
print(fruits)

#remove method is used to remove an item from the list
fruits=["grapes", "banana", "cherry","mango","orange"]
fruits.remove("banana")
print(fruits)

# if we want to remove an item from the list by index, we can use the pop() method. The pop() method removes the item at the specified index and returns it. If no index is specified, it removes and returns the last item in the list.

fruits=["grapes", "banana", "cherry","mango","orange"]
fruits.pop(2) 
fruits.pop() #removes the last item in the list  
print(fruits)

# we have delete method to remove an item from the list by index. The del statement can be used to delete an item at a specific index in the list.
fruits=["grapes", "banana", "cherry","mango","orange"]
del fruits[0] 
print(fruits)  

#sorting method is used to sort the items in the list in ascending order. The sort() method sorts the list in place, meaning that it modifies the original list and does not return a new list. The sort() method can also take an optional argument called reverse, which can be set to True to sort the list in descending order.
fruits=["grapes", "banana", "cherry","mango","orange"]
fruits.sort() #sorts the list in ascending order
print(fruits)
fruits.sort(reverse=True) #sorts the list in descending order  
print(fruits)  

#tuple is immutable data structure
#Tuple defination: Tuple is a collection of items which are ordered and unchangeable.

#indexing, slicing

#example of tuple immutability
fruits = ("apple", "banana", "cherry","mango","orange")
print(fruits)
print(fruits[4])
#fruits[0] = "grapes" #this will raise an error because tuple is immutable

fruits = ("apple", "banana", "cherry","mango","orange")
print(fruits[2:4]) #output: ( 'cherry', 'mango')

# tuple Immutable
# These methods not support - add, update , remove , insert , extend, sort

#tuple is immutable, so we cannot add, update, remove, insert, extend or sort the items in the tuple. However, we can convert the tuple to a list, perform the desired operations on the list, and then convert it back to a tuple.

#example of converting tuple to list and back to tuple
fruits = ("apple", "banana", "cherry","mango","orange")
fruits_list = list(fruits) #convert tuple to list
fruits_list.append("kiwi") #add item to list
print(fruits_list)
fruits = tuple(fruits_list) #convert list back to tuple
print(fruits)


# Sets
# use { }
# Store unique values
# not allow duplicates

#set is a collection of items which are unordered and unindexed. Sets are mutable, meaning that we can add or remove items from a set after it is created. However, sets do not allow duplicate items, so if we try to add a duplicate item to a set, it will be ignored.
#set is mutable, but the items in a set must be immutable. This means that we can add or remove items from a set, but we cannot change the value of an item in a set.

#example of set mutability
numbers = {10, 20, 30, 40, 50,80,90}
print(numbers)

#duplicate values are not allowed in set
numbers = {10, 20, 30, 40, 50,80,90,10,20,30}
print(numbers) #output: {10, 20, 30, 40, 50, 80, 90}


#Set mutable -> update, add, remove, insert etc 
# Set update method is used to add multiple items to a set. The update() method takes an iterable (such as a list, tuple, or another set) as an argument and adds all the items from that iterable to the set.
numbers = {10, 20, 30, 40, 50}
numbers.update([60, 70, 80]) #add multiple items to set
print(numbers)

#set add method is used to add a single item to a set. The add() method takes a single argument, which is the item to be added to the set.
numbers = {10, 20, 30, 40, 50}
numbers.add(600) #add single item to set
print(numbers)

#set remove method is used to remove an item from a set. The remove() method takes a single argument, which is the item to be removed from the set. If the item is not found in the set, it raises a KeyError.
numbers = {10, 20, 30, 40, 50}
numbers.remove(30) #remove item from set
print(numbers)  

#set discard method is used to remove an item from a set. The discard() method takes a single argument, which is the item to be removed from the set. If the item is not found in the set, it does nothing and does not raise an error.
numbers = {10, 20, 30, 40, 50}
numbers.discard(30) #remove item from set
print(numbers)

#set pop method is used to remove and return an arbitrary item from a set. The pop() method does not take any arguments and removes a random item from the set. If the set is empty, it raises a KeyError.
numbers = {10, 20, 30, 40, 50}
numbers.pop() #remove and return an arbitrary item from set
#numbers.pop(1) #remove and return an arbitrary item from set, but it does not take any arguments
print(numbers)

#set clear method is used to remove all items from a set. The clear() method does not take any arguments and removes all items from the set, leaving it empty.
numbers = {10, 20, 30, 40, 50}  
numbers.clear() #remove all items from set
print(numbers)

#set union method is used to combine two sets and return a new set that contains all the unique items from both sets. The union() method takes another set as an argument and returns a new set that contains all the unique items from both sets.
numbers1 = {10, 20, 30, 40, 50}
numbers2 = {60, 70, 80, 90, 100}
numbers3 = numbers1.union(numbers2) #combine two sets
print(numbers3) 

#set intersection method is used to find the common items between two sets and return a new set that contains only the items that are present in both sets. The intersection() method takes another set as an argument and returns a new set that contains only the items that are present in both sets.
numbers1 = {10, 20, 30, 40, 50}
numbers2 = {30, 40, 50, 60, 70}
numbers3 = numbers1.intersection(numbers2) #find common items between two sets
print(numbers3)

#set difference method is used to find the items that are present in one set but not in another set and return a new set that contains only those items. The difference() method takes another set as an argument and returns a new set that contains only the items that are present in the first set but not in the second set.
numbers1 = {10, 20, 30, 40, 50}
numbers2 = {30, 40, 50, 60, 70}
numbers3 = numbers1.difference(numbers2) #find items that are present in one set
print(numbers3)     #output: {10, 20}

#set symmetric_difference method is used to find the items that are present in either of the two sets but not in both sets and return a new set that contains only those items. The symmetric_difference() method takes another set as an argument and returns a new set that contains only the items that are present in either of the two sets but not in both sets.
numbers1 = {10, 20, 30, 40, 50}
numbers2 = {30, 40, 50, 60, 70}
numbers3 = numbers1.symmetric_difference(numbers2) #find items that are present in either of the two sets but not in both sets
print(numbers3) #output: {10, 20, 60, 70}

#set issubset method is used to check if a set is a subset of another set. A set A is considered a subset of set B if all the items in set A are also present in set B. The issubset() method takes another set as an argument and returns True if the set is a subset of the other set, and False otherwise.
numbers1 = {10, 20, 30, 40, 50}
numbers2 = {10, 20, 30}
print(numbers2.issubset(numbers1)) #output: True

#set issuperset method is used to check if a set is a superset of another set. A set A is considered a superset of set B if all the items in set B are also present in set A. The issuperset() method takes another set as an argument and returns True if the set is a superset of the other set, and False otherwise.
numbers1 = {10, 20, 30, 40, 50}
numbers2 = {10, 20, 30}
print(numbers1.issuperset(numbers2)) #output: True

#set isdisjoint method is used to check if two sets have no items in common. The isdisjoint() method takes another set as an argument and returns True if the two sets have no items in common, and False otherwise.
numbers1 = {10, 20, 30, 40, 50}
numbers2 = {60, 70, 80}
print(numbers1.isdisjoint(numbers2)) #output: True

# Dictionary method
# dictionary dtores the data as key-value pairs

student = {
    "name": "veera",
    "cousre": "FDE",
    "age" : 30
}
print(student)

#specific key calling 
student = {
    "name": "veera",
    "cousre": "FDE",
    "age" : 30
}
print(student["name"])

#specific key calling 
# if i declare duplicate values allowed laste value
student = {
    "name": "veera",
    "cousre": "FDE",
    "age" : 30,
    "age" : 40
}
print(student)

## update 
student = {
    "name": "veera",
    "cousre": "FDE",
    "age" : 30
}
student["age"] = 40 
print(student)

#adding new record
student = {
    "name": "veera",
    "cousre": "FDE",
    "age" : 30
}
student["city"] = "bangalore"
print(student)

#adding new record
student = {
    "name": "veera",
    "cousre": "FDE",
    "age" : 30
}
student["student_name"] = student.pop("name")
print(student)
