#variable
name= "amar"
print(name)

#creating a list
nums=[1,2,3,8,4,5,"ababs"]
print(nums)

#Accessing List Items
print(nums[2])

#Modifying a List
nums[6]="abbas"
nums.append(45)
nums.insert(2,33)
nums.remove("abbas")
nums.pop(0)
del nums[2:5]
nums.extend([22,33,44,55,66,77,88,99])
print(nums)

#tuple
# Using parentheses
my_tuple = ("apple", "banana", "cherry")
another_tuple = 1, 2, 3
# Single-item tuple (needs a comma)
single_item = ("hello",)
print(type(single_item))  

#Creating a set
my_set = {1, 2, 3, 3, 2}
print(my_set)  # Output: {1, 2, 3} → duplicates removed
another_set = set([4, 5, 6])
print(another_set)
fruits = {"apple", "banana"}
fruits.add("cherry")       # Add a single element
fruits.update(["mango", "orange"])  # Add multiple elements
fruits.remove("banana")    # Remove element (error if not found)
fruits.discard("kiwi")     # Remove element (no error if not found)
print(fruits)

#Dictionary
person = {
    "name": "Amar",
    "age": 25,
    "is_dev": True
}

print(person["name"])
keys=["name","age"]
values=["Amar",27]
data=dict(zip(keys,values))
print(data)