"""
        NESTED IF ELSE QUE
1. marks = float(input("Enter your marks: "))

if marks >= 90:
    print("Grade A ")
else:
    if marks >= 75:
        print("Grade B ")
    else:
        if marks >= 60:
            print("Grade C ")
        else:
            print("Fail ")

2. a = float(input("Enter first side: "))
b = float(input("Enter second side: "))
c = float(input("Enter third side: "))

if a + b > c and b + c > a and a + c > b:
    if a == b and b == c:
        print("Equilateral triangle ")
    else:
        if a == b or b == c or a == c:
            print("Isosceles triangle ")
        else:
            print("Scalene triangle ")
else:
    print("Invalid triangle ")

3.ch = input('Enter a number: ')

if ch.isupper():
    print('uppercase character ')
else :
    if ch.islower():
        print('lowercase character ')
    else :
        if ch.isdigit():
           print('digit ')
        else :
            print('special character ')

4.units = float(input("Enter electricity units: "))

if units < 0:
    print("Invalid units ")
else:
    if units <= 100:
        bill = units * 5
    else:
        if units <= 200:
            bill = 500 + (units - 100) * 7
        else:
            bill = 1200 + (units - 200) * 10

    print("Electricity bill: ", bill)

5.username = input("Enter username: ")
password = input("Enter password: ")

if username == "admin":
    if password == "admin123":
        print("Login successful")
    else:
        print("Incorrect password ")
else:
    print("Incorrect username ")

6.s1 = float(input("Enter subject marks: "))
s2 = float(input("Enter subject marks: "))
s3 = float(input("Enter subject marks: "))

if s1 >= 40:
    if s2 >= 40:
        if s3 >= 40:
            print("Pass")
        else:
            print("Fail in subject 3 ")
    else:
        print("Fail in subject 2 ")
else:
    print("Fail in subject 1 ")

7.age = int(input("Enter your age: "))
salary = float(input("Enter monthly salary: "))
score = int(input("Enter credit score: "))

if age >= 21:
    if salary >= 25000:
        if score >= 700:
            print("Eligible for loan ")
        else:
            print("Credit score is too low ")
    else:
        print("Salary is too low ")
else:
    print("Age criteria not fulfilled ")

          ELIF QUE
8.day = int(input("Enter day number: "))

if day == 1:
    print("Monday ")
elif day == 2:
    print("Tuesday ")
elif day == 3:
    print("Wednesday ")
elif day == 4:
    print("Thursday ")
elif day == 5:
    print("Friday ")
elif day == 6:
    print("Saturday ")
elif day == 7:
    print("Sunday ")
else:
    print("Invalid day number ")

9.percentage = float(input("Enter percentage: "))

if percentage < 0 or percentage > 100:
    print("Invalid percentage ")
elif percentage >= 90:
    print("Grade A ")
elif percentage >= 75:
    print("Grade B ")
elif percentage >= 60:
    print("Grade C ")
elif percentage >= 40:
    print("Grade D ")
else:
    print("Fail ")

10.signal = input("Enter traffic signal colour: ")

if signal == "red":
    print("Stop ")
elif signal == "yellow":
    print("Prepare to stop ")
elif signal == "green":
    print("Go ")
else:
    print("Invalid signal ")

11.temp = float(input("Enter temperature: "))

if temp < 20:
    print("Cold")
elif temp <= 30:
    print("Warm")
else:
    print("Hot")

12.num = int(input("Enter a number: "))

if num <= 9:
    print("Single-digit number ")
elif num <= 99:
    print("Double-digit number ")
else:
    print("Multi-digit number ")

13.score = float(input("Enter performance score: "))

if score < 0 or score > 100:
    print("Invalid score")
elif score >= 100:
    print("Excellent")
elif score >= 75:
    print("Good")
elif score >= 50:
    print("Average")
else:
    print("Poor")
"""


























































        


















