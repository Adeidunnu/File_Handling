#Error Handeling
#Try / except
#this wrap risky code in try , if it false, except runs instesd of crashing

# try:
#     age = int(input('Please enter your age : '))
#     print('Next year, you kill be', age + 1)
# except ValueError :
#     print('Please enter a valid number (e.g 10)') 
       
#MULTIPLE except blocks
# s = input('Enter a number to divide by 100 : ')   

# try:
#     n = int(s)
#     print(100/n)
    
# except ZeroDivisionError :
#     print('Cannot divide by zero')
    
# except ValueError:
#     print('Print please enter digit only')            
    
#Except as e

# try :
#     import not_a_real_Module 
# except ModuleNotFoundError as e:
#     print('Import Failed', e)   
    
#Ellse and finally
#else runs only if no exceptions happened
#Finally runs always (sucess or failures) -> great for cleanup(closing files, releasing connections)

# try:
#     f = open('scores.txt', 'r')
#     data = f.read()
    
# except FileNotFoundError:
#     print('Scores .txt not found')
        
# else:
#     print ('File loaded. Length ',len(data))
    
# finally:
#     try:
#         f.close()
#     except:
#         pass                

#Landing exceptions in loops
nums = ['10','abc', '20']
total = 0

for s in nums:
    try:
        total += int(s)
    except ValueError :
        print (f'skipping bad entry {s}')  
print('Total = ',total)

#Raising your own exceptions
# We use raise when we detect a bad situation and when we are going to get a logical error

def set_age(age):
    age = int(input ('Enter your age: '))
    if age < 0:
       raise ValueError('Age cannot be negative')
    return age

# try:
#     set_age(-3)
# except ValueError as e:
#     print('shey them no born you, you cannot be negative : ', e)         
    
#assert
#  is a compact way to check condition where development
# def average(a,b):
#     assert isinstance(a,(int,float)) and isinstance(b,(int,float)), 'Numbers only'
#     return (a + b)/2
     