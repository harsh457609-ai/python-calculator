#PP using For Loop to count and print numbers are divisible by 3:-
# a=int(input("enter a starting number:-"))
# b=int(input("enter a ending number:-"))
# count=0
# for d in range(a,b):
#     if d%3==0:
#         count=count+1
#         print(d)   
# else:   
#      print("total numbers are divisible by three are:-",count)

# #infinite loop in Range function in for loop:-
# for i in range(16**9):
#     print(i)
#range function in for loop on different parameters:-
# for a in range(2,20,2):
#     print(a)

# star(*) pattern using nested loops:-
# r=5
# for i in range(1,r+1):
#     for x in range(r-i):
#         print(" ",end=" ")
#     for j in range(i):
#         print("*",end=" ")
#     print()

# break statement work:-
# num=int(input("enter number"))
# if num>1:
#     for i in range(2,num):
#         if (num%i)==0:
#          print("yes",num,"is even number")
#          break
#     else:
#          print(num,"is not an even number")
# else:
#     print("invalid input")

#patterns using loops:-
# n=int(input("enter no of rows you want here:-"))
# for i in range(1,n+1):
#     for j in range(65,65+i):
#         print(chr(j),end=" ")
#     print()

# pattern(1,22,333,4444,55555):-
# for x in range(1,6):
#     for i in range(x):
#         print(x,end="")
#     print()
# num=input("Enter number using +:-").split(",")
# print(num)
# print(type(num))
# sum=0
# for i in num:
#     sum=sum+int(i)
# print(sum)
# print(type(sum))

# #TUPLES:-
# a=([1,2,3,4],[5,6,7,8])
# print(a[1][1])

#star pyramid pattern in python usinng For loop:-
# r=5
# for i in range(1,r+1):
#     for x in range(r-i):
#         print(" ",end=" ")
#     for j in range(2*i-1):
#         print('*',end=" ")
#dc={'a':3,'b':4,'c':1}
#print(sorted(dc.items()))

# Example with zip() function:-
# names = ["Alice", "Bob", "Charlie"]
# ages = [25, 30, 35]
# Combine lists using zip
# for name, age in zip(names, ages):
#     print(f"{name} is {age} years old")

# Example without zip() function using len function and index values:-
# names = ["Alice", "Bob", "Charlie"]
# ages = [25, 30, 35]
# Using index-based iteration:-
# for i in range(len(names)):
#     print(f"{names[i]} is {ages[i]} years old")

#simple code to check no.is peime or not:-
# n=int(input("enter a number to check its prime or not:-"))
# if n/n==1 and n%2!=0:
#     print("its prime")
# elif n==2:
#     print("its prime")
# else:
#     print("its not a prime")

#Working of Recursion:-
# def factorial(n):
#     if n == 0 or n == 1:  # Base case
#         return 1
#     else:
#         return (n * factorial(n - 1) )
# x=factorial(5)
# print(x)
#local and global variable in functions:-
# a = 15     #Global variable 
# function to change a global value  
# def change(): 
 #increment value of global variabxle a by 5  
#     global a
#     a = a + 5 
#     print(a)  
# change() 
#Program : Write a function to find the maximum of 2 no and return the result.
# def MAX(a,b):     
#     """function to calculate the sum of 2 no"""   
#     if a>b :         
#         r=a     
#     else:        
#         r=b     
#     return r 
# a=30 
# b=20 
# r=MAX(a,b) 
# print("Maximum =",r)

# Program : Write a function to calculate the factorial of number and return the result.  
# def  fact(n):
#     "function to calculate the factorial of no" 
#     f=1
#     i=1
#     while (i<=n):
#         f=f*i
#         i=i+1
#     return(f)
# a=5
# r=fact(a)
# print("fact=",r)
#using for loop with function for find factorial:-
# def fact(n):
#     f=1
#     for i in range(1,n+1):
#         f=f*i
#     return f
# a=fact(5)
# print(a)

# Program : Write a function to modify the items in the existing list.  
# def changeme(mylist):      
#     print ("Values inside the function before change: ",mylist )        
#     x=mylist.copy()
#     x[2]=50    
#     print ("Values inside the function after change: ", x)     
# #Now you can call changeme function 
# mylist = [10,20,30] 
# changeme( mylist )
# print ("Values outside the function: ", mylist)

#Date & Time modules in python:-

#Print date and time both:-
# import datetime as dt
# a=datetime.datetime.now()
# print(a)

#only date:-
# x=dt.date.today()
# print(x)

#only time:-
# a=dt.datetime.now()
# x=a.time()
# print(x)

# from datetime import date
# t = date.today()
# print("Current year:", t.year)
# print("Current month:", t.month)
# print("Current day:", t.day)
# a=time(11, 34, 56) 
# print("hour =", a.hour) 
# print("minute =", a.minute) 
# print("second =", a.second) 
# print("microsecond =", a.microsecond)


#Calender Module in python:-

# 1. Print given argument year and month calendar using month() method:-
# import calendar
# a=calendar.month(2025,6)
# print(a)

# 2. print full years calendar including all months in year usinf prcal() method:-
# s=calendar.prcal(2026)
# print(s)

# All Date & time functions in Python:-
# import datetime as dt
# x=dt.datetime.now()
# print(x)#gives Date & Time of now
# print(x.strftime("%a"))#weekday short 
# print(x.strftime("%A"))#full weekday name 
# print(x.strftime("%w"))#weekday as number 
# print(x.strftime("%d"))#day of month 
# print(x.strftime("%b"))#month name short 
# print(x.strftime("%B"))#month name full 
# print(x.strftime("%m"))#month as a number
# print(x.strftime("%y"))#year short 
# print(x.strftime("%Y"))#year full 
# print(x.strftime("%H"))#Hour-24 
# print(x.strftime("%I"))#Hour-12 
# print(x.strftime("%M"))#minute 
# print(x.strftime("%S"))#second
# print(x.strftime("%p"))#Am/Pm 
# print(x.strftime("%j"))#day number of year 
# print(x.strftime("%U"))#week number of year sunday as the first 
# print(x.strftime("%W"))#week number of year monday -----
# print(x.strftime("%c"))#local date & time
# print(x.strftime("%x"))#local version date 
# print(x.strftime("%X"))#local version time

# Maths Module in python:-

# import math 
# a=math.pow(2,3)
# print(a)
# a=math.ceil(30.5)
# print(a)
# a=math.floor(30.5) 
# print(a)
# a=math.sqrt(25)
# print(a) 
# a=math.fabs(-30.5) 
# print(a)
# a=math.factorial(5)
# print(a)
# a=math.gcd(15,5)
# print(a)

##File Handling:-
# x=open("sample.txt","w+")
# x.write("Rai")
# x.seek(0)
# print(x.read())
# x.close()

# x=open("sample.txt","r+")
# print(x.read())
# x.write("Rai")
# x.close()

#Use of with keyword in File Handling:-
# with open("sample.txt","r+") as x:
#    print(x.read())
#    x.write("Harsh rai")

#Properties in file handling in python:-
# f=open("sample.txt",'w') 
# print("file name is:",f.name)  
# print("file mode is:",f.mode)  
# print("is file readable:",f.readable()) 
# print("is file writable:",f.writable()) 
# print("is file closed:",f.closed)  
# f.close() 
# print("is file closed:",f.closed) 

#write a program to copy contents of the first file in to the second file 
# f1=open("sample.txt",'r') 
# f2=open("copy.txt",'w') 
# for i in f1: 
#     f2.write(i) 
# print("copy data successfully....") 
# f1.close() 
# f2.close() 
# f2=open("copy.txt",'r') 
# print(f2.read())

#Packages making and importing:-
# import MyPkg.P1.m1
# import MyPkg.P1.m2
# print("Objects in P1 - m1 module ")
# print(dir(MyPkg.P1.m1))
# print("Objects in P1 - m2 module ")
# print(dir(MyPkg.P1.m2))
# print("Accessing P1 - m1 module ")
# MyPkg.P1.m1.show("Ajay")
# print("Accessing P1 - m1 module ")
# print(MyPkg.P1.m1.Employee["name"])
# print("Accessing P1 - m2 module ")
# print("Sum : ", MyPkg.P1.m2.sum(20,20))
# print("Accessing P1 - m2 module ")
# print(MyPkg.P1.m2.Employee["name"])

#pattren mathching in python:-
# import re 
# x = re.search(r"\d", "My Age is 25") 
# print(x)   
# print(x.group())   