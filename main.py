# collection = single "variable" used to store multiple values
#   List    = [] ordered and changeable. Duplicates OK
#   Set     = {} unordered and immutable, but Add/Remove OK. NO duplicates
#   Tuple   = () ordered and unchangeable. Duplicates OK. FASTER THAN LISTS

fruits = ("Apple","Orange","Banana","Coconut","Apple")

# print(fruits[::-1])
# print(dir(fruits))
# print(help(fruits))
# print(len(fruits))
# To find if a value is within a collection, use the in operator
# print("Apple" in fruits)





# LIST METHODS
# We can change the value of elements in a List
# fruits[1] = "Pineapple"

# append = Adds a value to the ends of a List
# fruits.append("Pineapple")


# fruits.remove("Apple")


# .insert = Adds a value to a given index
# fruits.insert(1,"Melon")


# Sorts in alphabetical order
# fruits.sort()


# Reversed in the order of the list
# fruits.reverse()
# To reverse alphabetical order, use .sort then .reverse in the next line


# To remove all elements, use .clear()
# fruits.clear()


# To return the index of a value, use .index and list an element
# print(fruits.index("Coconut"))


# To count how many values there are in a list use .count
# print(fruits.count("Apple"))




# SET METHODS
# Sets work well when working with constants
# Cannot use index operator within a set, set is unordered.
# Cannot change value of set, but can add/remove


# fruits.add("Pineapple")
# fruits.remove("Coconut")


# .pop methods removes whatever element is first, but order is random
# fruits.pop()
# fruits.clear()




# TUPLE METHODS
# print(fruits.index("Apple"))
print(fruits.count("Apple"))

for fruit in fruits:
    print(fruit)