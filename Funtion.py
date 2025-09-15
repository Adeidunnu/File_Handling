#FUNTIONS

# def greet():
#     print('Hello,welcome to python')
    
    
# greet()  

# #Funtions without parameters
# def greet(): 
#     print('Hello,welcome to python')
    
    
# greet()

# #Funtion with parameter
# def greet(name):
#     print(f'Hello {name}, Welcome')
    
# greet('grace')
# greet('idunnu')    
     
# #Funtion with multiple parameters
# def add(a,b):
#     print('sum', a + b)
# add(150,200)

# #Funtions with return value
# def multiply(a,b):
#     return a*b
# result = multiply(47,98)
# print(result)
        
#Funtions with default parameters
# def paper(name='A4'):
#     print('Buy ', name)
# paper()
# paper('A3')    

# #Funtions with key word arguments
# def introduce(name ,age):
#     print(f'My name is {name} ; I am {age} years old')
    
# introduce(name='Grace',age=21)      

# #Funtions with returning multiple value
# def cal(a,b):
#     return a+b , a-b
  
# add, subtract = cal(500,350)
# print('Sum :', add)
# print('Subtract :',subtract) 

# Scope of variables
# global variables - declared outside a funtion(accessibe anywher)
# local variable - decleard inside s funtion only accsable in that funtion

# x = 10 #global variable

# def fun(y):
#     y = 5 #local variable
#     return(y)
# print('Inside',x)
# fun()
# print('Outside',x )    

# #Docstrings -- Document strings, they are used to describe a function

# def square(n):
#     '''This funtion returns the square of a number'''
#     return n*n
# print (square(4))
# print (square.__doc__) 

# built in funtions - they are funtions that are already provided by the python e.g print(), len(),mmax(), min() eg
#User-defined --Funtions that we create ourselves
