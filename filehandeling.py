#In python we use the built in 'open ()'

#Opening
#open(path, mode, encoding....)

#Goldenrule -- Always use with open(...) as f : .. it auto closes the file , even if errosrs happen

#Read the entire file
# with open('notes.txt', 'r', encoding='utf-8') as f:
#     data = f.read()
#     print(data)
    
# #Write
# with open('note.txt', 'w', encoding='utf-8') as f:
#      data = f.write('Hello grace\n')
    
# #Append (add to the end)
# with open('notes.txt','r', encoding='utf-8') as f:
#     f.write ('I am 100 years old \n')  
    
# #Reading tecnologies
# with open('score.txt', 'r', encoding='utf-8') as g:
#     text = g.read() #open all files, ok for small files
    
# with open('score.txt', 'r', encoding='utf-8') as f:
#     line = f.readline() #one line (includes '\n if present) 
           
# with open('score.txt', 'r', encoding='utf-8') as d:
#     for line in d:
#         print(line.strip()) #line is just a variable , it removes space
        
# with open('score.txt', 'r', encoding='utf-8') as d:                 
#        lines = d.readline()  #List of lines (Ok for small files) 
       
#filing is used for storage, because the terminal forgets the code after writing .filling is the used to store the code

#Writing Safely
#Overwrite means to replace
#When apppending you add data to the back
#Writing
# with open('scores.txt', 'w', encoding='utf-8') as f:
#     f.write('Title : Class Scores\n')
#     f.write('Grace: 85\nIduunu: 90\n')

# with open('scores.txt', 'a', encoding='utf-8') as f:
#     f.write('Promise: 95\n')
    
# #To avoid corruption --mWrite to a temp file, then replace automaticaly 
# #Difference btw library and module is that u impot library(.e.g random), libraries are modules but not the othetr way round
# # os is a library that helps to interact with the python to fetch those things downloaded for u


# import os
# content = 'Safe Update\n'
# with open('scores.txt.temp', 'a', encoding= 'utf-8') as f :
#     f.write(content)
    
# os.replace('scores.txt.temp', 'scores.txt')   
    
#Pathlib
#It is a module in python it is an object oriented way to interact with file system paths
# from pathlib import Path
# base = Path.cwd()#cwd means current working directory
# data_dir = base / 'data'
# data_dir.mkdir(exist_ok=True) 

# file_path = data_dir / 'scores.txt' 
# with file_path.open('w', encoding='utf-8') as f:
#     f.write('My name is Grace\nI scored 90')
    
# # A data base is where user credentials is stored 

# #Checking existence
# if file_path.exists():
#     print('Found')
# else:
#     print('missing')    

# #Reading/ writing CSV (comma - seperated value)   
# import csv

# rows = [
#     ['names', 'scores'],
#     ['Grace', 'GO'], 
#     ['Idunnu', '80'],
#     ]
# with open('scores.csv', 'w', encoding='utf-8') as f:
#     writer = csv.writer(f)
#     writer.writerow(rows)
    
# with open('Scores.csv', 'r', encoding='utf-8') as f :
#     reader = csv.reader(f)
#     for row in reader:
#         print(row)
        
#newline=''-- prevents extra blank lines -- (windows)   



#Reading/writing Structured data
import json           # IT EXPOSED AN API , IT IS USED FOR STRUCTURED DATA            API is what connnects the front end to the back end
student = {
    'Grace': {'age':50,'scores':{'english':80, 'maths':90}},
    'idunnu':{'age':16,'scores':{'english':85 ,'maths':95}}
    }
with open('student.json', 'w', encoding='utf-8') as f:
    json.dump(student, f, ensure_ascii=False, indent=2)
    
with open('student.json', 'r', encoding='utf-8') as f:
    loaded = json.load(f)
    
print(loaded['Grace']['scores']['maths'])  #they are characters called ascii,   
   
try:
    with open ('scores.txt', 'r', encoding='utf-8') as f:
        data = f.read()
except FileNotFoundError:
    print('File not found')
    
#path  is also known as dirctory   
                       