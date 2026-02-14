# n= 1
# while(n <=10):
#     print(f"{n} x (27) = {n*27}")

#     n += 1
# n = 1
# while(n <= 10):
#     if(n % 3 ==0):
#         n += 1
#         continue
    
#     print(n)

# word = "artifical intelligence"
# count = 0;
# for letter in word:
#     if letter == "l" in word:
#         count += 1;
# print(count)

# word =  "artificial"

# count = 0

# for letter in word:
#     if(letter == "a") or (letter == "e") or (letter == "i") or (letter == "o") or (letter == "u"):
#         count += 1;
# print(count)

# sum = 0
# n = 15
# for i in range(1,6,1):
#     sum += i
# print(sum)    



# def avg(a,b,c):
#     average = a+b+c
#     return average/3

# print(avg(2,2,2))    


# n factorial


# def factorial(n):
#     fact = 1
#     for i in range(1,n+1):
#         fact = fact*i
        
#     return fact
    
    

# n = int(input(" enter number : "))

# print(factorial(n))



 # DAY 3 ASSIGMENT QUESTIONS 

# 1 Q1. Write a program that takes as input. Using conditional statements, 
# calculate the finaltax rate based on these rules:
# • If salary < 30,000 → 5%
# • If salary is 30,000–70,000 → 15%
# • If salary > 70,000 → 25%


# salary = int(input("enter salary: "))

# if(salary < 30,000):
#     n1 = salary * (5/100)
#     print("final tax is : ", n1)

# elif(salary > 30,000) and (salary < 70,000):
#     n2 = salary * (15/100)
#     print("final tax is : " ,n2)

# elif(salary > 70,000):
#      n3 = salary * (25/100)
#      print("final tax is : ", n3)

# Q2. Write a function that takes two integersand and prints all even 
# numbers between them (inclusive)

# def even(a,b):
#     for i in range(a ,b+1):
#         if i % 2 == 0:
#             print(i)
# even(5,20)

# Q3. Write a function that prints the digits of a number, .
# For eg: , there are 3 digits in it 3, 1 and 2 & we need to print them.


# n =  input(" number enter kro : ")

# def numbers(n):
#     for var in n:
#         print(var)

# numbers(n)



# # Q4. Write a function to return the count the number of digits in a number, .

# n = input("enter number: ")


# def counting(n):
#     count = 0
    
#     for i in n:
#         count += 1

#     print(count)

# counting(n)


# Q5. Write a function to return the sum of digits of a number, .

# n = input("enter number: ")

# def summing(n):
#     total  = 0
#     for i in n:
#         total += int(i)
        
#     return total



# result = summing(n)

# print(result)


# 6. Write a program to print all numbers from 1 to 100 that are divisible by both 3 
# # and 5.

# for i in range(1,100+1):
#     if i % 3 ==0 and i % 5 == 0:
#            print(i)

# Q7. Design a program to continuously input a number from number & print if it is 
# positive or negative until the user enters “Quit”

# user =""
# while( user.lower()  != "quit"):
     
#      user = input("enter a user: ")
#      if user.lower() == "quit":
#           break
#      num = float(user)
#      if num > 0:
#           print("positive")
#      elif num <0:
#           print("negative")
#      else:
#           print("it is zero")

# Q8. Letʼs create a Simple Calculator that performs arithmetic operations. Create
# a function calculator(a, b, operation) that performs addition, subtraction,
# multiplication, or division based on the operation parameter.
# [ parameter can have values , , & .

# def calculator(a,b,operation):
    
#     match operation:
        
#             case "+":
#                     return a+b
                    
#             case "-":
#                     return a-b
#             case "*":
#                     return a*b
#             case "/":
#                   if b != 0:
#                        return a/b
#                   else:
#                          print("can not be divide by 0")
#             case _:
#                   print("wrong operation")
# a = int(input("enter vlaue of a: "))
# b = int(input("enter value of b: "))
# operation = input("Choose operation ('+', '-', '/', '*'): ")

# result = calculator(a,b,operation)

# print(result)


# Q9. Write a function that returns true if is a prime number and 
# false otherwise, using a loop.

# def prime(n):
    
#     if n < 0:
#         print("negative number prime nhi hota ")
#     for i in range(2,n):
#         if n % i == 0:
#             return False
        
#     return True
# n =  int(input("enter a number:"))

# isprime = prime(n)

# print(isprime)


# Q10. Letʼs create a “NumberGuessing Game”. Given a secret number (already 
# decided by you), write a program that asks the user to guess it and prints:
# • "too high" if the guess is above the number
# •"too low" if the guess is below
# •""correct" if the guess matches

# num = int(input("enter a number: "))

# guess_num = 6

# if num == guess_num:
#     print("correct guess",num)
# elif num > guess_num:
#     print("too high")

# elif(num < guess_num):
#     print("too low")
