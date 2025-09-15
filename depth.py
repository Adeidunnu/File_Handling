#DATA STRUCTURES IN DEPTH
#Nested list
# students = [['Grace',85,90,100], ['Idunnu', 96 ,70, 99],['Promise',75,80,100]]
# print (students[1][2])

# #Itration over nested list
# for student in students:
#     names = student[0]
#     scores = student[1:]
#     print(f"{names}'scores: {scores}")

#Nested dictonaries
# student_records = {
#     'Grace ': {'age' : 50, 'maths':10, 'English':12},
# 'Idunnu ': {'age' : 16, 'maths':100, 'English':82},
# 'Promise': {'age' : 17, 'maths':90, 'English':72},
# }
# print(student_records['Grace ']['maths'])

# #Iteration over nested dictionaries
# for name, details in student_records.items():
#     print(F'Student: {name}')
#     for subject, value in details.items():
#         print(f'{subject} : {value}') 
        
#Nested sets
class_A = {'Grace', 'Idunnu', 'Promise'}
class_B = {'Promise', 'Jessica', 'Ayo'}

# #Union
print (class_A |class_B)

#Intersection
print (class_A & class_B) 

#Difference
print(class_A - class_B)           