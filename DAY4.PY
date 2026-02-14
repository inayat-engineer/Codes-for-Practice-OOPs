# Assignment Problems
# Q1. Ask the user for a string and check whether it is a palindrome or not.
# A is a string which is same when we read it forward & backward. Eg -
# “madam”, “racecar” etc.
# palindrome
# [ - A palindrome string is equal to the reversed version of the string. We can
# use a loop to reverse the string manually. ]


    #METHOD 1

# user = input("enter a string: ")


# if user == "".join(reversed(user)):
#         print(f"yes it is palindrome")

# else:
#         print("it is not plaindrome")

# METHOD 2

# user = input("enter a string: ")
# hum = user[::-1]
# if user == hum:
#     print(f"ya rahi utli string: {hum}")
# else:
#     print("ya palndrome nhi hosakhti")

# Q2. Given a list of integers compute the average of all numbers in the list

# num_list = [1,2,3,4,5,5,6]
# addition = 0
# for i in num_list:
#     addition += i
#     average= addition/len(num_list)

# print(average)

# nput two lists of integers from the user. Merge them into one list and sort the
# result.
# Q3
# Eg - list1 = [1, 2, 7] , list2 = [2, 4, 5]
# result = [1, 2, 3, 54, 5, 7]

# l1 = input("enter values of list 1: ")
# l2 = input("enter values of list 2: ")

# list1 = [int(x) for x in l1.split(',')]
# list2 = [int(x) for x in l2.split(',')]


# merge = (list1+list2)
# merge.sort()

# print(merge)

# Q4. Given a tuple of integers, create:
# • A tuple of all even numbers
# • A tuple of all odd numbers

# main_tpl = (1,2,3,4,5,6,7,5,4,7,8,55)
# even_list = []
# odd_list = []
# for i in main_tpl:
#     if i % 2 == 0:
#         even_list.append(i)
#     else:
#         odd_list.append(i)

# even_tpl  = tuple(even_list)
# odd_tpl = tuple(odd_list)
# print(even_tpl)
# print(odd_tpl)

# Q5. Create a dictionary where:
# • Keys = student names
# • Values = marks (integer)
# Write a menu-based program where user presses a key (’A’, ‘B’, ‘C’, ‘D’)
# depending on the operation they want to perform on the dictionary:
# 1. A - Add a student
# 2. B - Update marks
# 3. C - Search for a student
# 4. D - Display all students and marks


# dictionary =  {
#     "ali": 50,
#     "Ahmed": 80,
#     "asif": 60,
#     "jabir":56
# }
# user =  input("enter a key: 'A','B','C','D': ").lower()

# match user:
#     case 'a':
#         case1 = input("so you want to add a student ok, tell the name of studnent: ")
#         case1.append(dictionary)
#         print("stuent name is added ")
#     case 'b':
#         name = input("so you want to update marks tell me the name: ")
#         marks = int(input("enter the marks you want to update: "))
#         dictionary.update(name).marks
#         print(f"updated {dictionary}")
#     case 'c':
#         searching_name = input("enter name you want to search: ")
#         dictionary.item(searching_name)
#         print("searching_name")
#     case 'd':
#         printing =  dictionary.values()
#         print(printing)


# dictionary = {
#     "ali": 50,
#     "ahmed": 80,
#     "asif": 60,
#     "jabir": 56
# }

# print("Menu:\nA - Add Student\nB - Update Marks\nC - Search Student\nD - Display All")
# user = input("Enter your choice: ").lower()

# match user:
#     case 'a':
#         # Add new student
#         name = input("Enter student name: ")
#         marks = int(input("Enter marks: "))
#         dictionary[name] = marks
#         print(f"{name} added successfully!")

#     case 'b':
#         # Update marks
#         name = input("Enter name to update: ")
#         # Check karte hain ke banda list mein hai bhi ya nahi
#         if name in dictionary:
#             marks = int(input("Enter new marks: "))
#             dictionary[name] = marks
#             print(f"{name}'s marks updated to {marks}")
#         else:
#             print("Student not found!")

#     case 'c':
#         # Search
#         name = input("Enter name to search: ")
#         if name in dictionary:
#             print(f"{name} has {dictionary[name]} marks.")
#         else:
#             print("Student not found.")

#     case 'd':
#         # Display All
#         print("--- Class Result ---")
#         for key, value in dictionary.items():
#             print(f"{key} : {value}")

#     case _:
#         print("Invalid Option selected")


# Q6. Given a list of words:
# words = ["apple", "banana", "kiwi", "cherry", "mango"]
# Create a dictionary that maps each word to its length.
# Example:
# {"apple": 5, "banana": 6, "kiwi": 4, ...}



# words = ["apple", "banana", "kiwi", "cherry", "mango"]
# new_dict = {}

# for item in words: 
#     size = len(item)
#     new_dict.update({item:size})
    

# print(new_dict)


#  Write a program that takes a string from the user and prints the number of
# spaces in the string.


# string = input("enter a string with spaces becuase we are gonna count spaces: ")

# count = 0

# for i in string:
#     if i == " ":
#         count += 1

# print(count)


# Q8. Write a program to check whether two lists share no common elements.

list1 = [1, 2, 3, 4]
list2 = [5, 6,4, 7, 1,2,3,8]
# list1 = [1, 2, 3] list2 = [3, 4]
# match_found = False
# for item in list1:
#     if item in list2:
#         match_found = True
#         print(item)
        
# if(match_found):
#     print("luckly some are same")
# else:
#     print("no item match")


# SECOND METHOD

# set1 = set(list1)

# set2 = set(list2)

# common_elements = set1 & set2
# print(common_elements)


# Q9. Given a list, print all elements that appear more than once in the list.

# lis = [1,2,3,4,5,6,6,7,8,8,7,6,5,43,3,]

# unique =  set()

# duplicate = set()

# for item in lis:
#     if item in unique:
#         duplicate.add(item)
#     else:
#         unique.add(item)

# print(unique)
# print(duplicate)

# Q10. Ask the user for a string and print:
# • All unique characters
# • The count of unique characters


user = input("Enter a string: ")

unique_char = set()

# Step 1: Loop chalayen
for item in user:
    # Step 2: Bina soche samjhe add karein
    # Set duplicate ko khud hi rok dega
    unique_char.add(item)

# Step 3: Result print karein
print(f"Unique characters: {unique_char}")
print(f"Total count: {len(unique_char)}")