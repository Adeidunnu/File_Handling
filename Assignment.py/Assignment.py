# 1.	Write a function that takes two numbers and returns their average.

def average(a,b):
    return(a+b/2)
result = average(22,28)
print(result)

# 2.    Write a function that checks if a number is even or odd.

def even (a):
    return(a % 2 ==0 )
result  = even(33)
if result is True:
   print('Even')
else:
    print('Odd') 
    
# 3.	Write a function greet_user(name, age) that prints “Hello [name], you are [age] years old.”
    
def greet_user(name, age):
    print(f'hello {name} you are {age} years old. ')  
    
greet_user(name='Idunnu',age=15)  


# 4.	Write a function that returns both the square and cube of a number.   
def power (a,b,d):
    return a**b ,a**d
square, cube = power(19,2,3)
print('square root: ',square)
print('Cube Root : ', cube)

         

    
