#CALCULATOR
name = input('Please enter your name : \n' )
print (f"WELCOME, {name} to idunnu's calculator!! \n")
print(f'Thank you, {name} for choosing my calculator\n')

try:
    num1 =float(input(f'Please, {name} enter your first number : \n'))
    num2 = float(input(f'Please, {name} enter your second number : \n'))
    op = input('Enter Operator (+, -, *, /, **, //, % ) : \n ') 
    
    if op == '+':
       print ('Result = ', num1 + num2)
    elif op == '-':
       print('Result = ', num1 - num2)   
    elif op == '*':
       print('Result = ', num1 * num2)
    elif op == '/':
       print ('Result = ', num1 / (num2))   
    elif op == '//':
       print('Result = ', num1 // num2 )  
    elif op == '%':
       print ('Result = ', num1 % num2)   
    else :
      raise ValueError(f'Invalid Operator, {op}')
except ZeroDivisionError:
    print ('Cannot divide a number by zero !! \n')
    print ('Please do not divide a number with zero next time ')                
except Exception as e:
    print ('Unexpcted error : ', e)

    
