# 1.)Create a nested list matrix that represents a 3x3 grid: Write code to:
#Print the sum of the diagonal elements (1 + 5 + 9)

matrix = [[1,2,3],
          [4,5,6],
          [7,8,9]]
diagonal_sum = 0
for i in range (len(matrix)):
    diagonal_sum += matrix[i][i]
print(f'Sum of digonal = {diagonal_sum}')  

# b.)Print the second column as a list ([2, 5, 8]).
matrix2 = [[1,2,3],
           [2,5,6],
           [7,8,9]]

diagonal_sum2 = 0
for i in range(len(matrix2)):
    diagonal_sum2 += matrix2[i][i]
print(f'the sum of the diagonal = {diagonal_sum2}')  

# 2,) 2)Given a list of students and their marks: data = [
#   ["Grace", [85, 90, 88]],
#   ["Idunnu", [78, 82, 91]],
#   ["Promise", [92, 88, 95]]
# ]
# Write code to find and print the student with the highest average score

data = [
  ["Grace", [85, 90, 88]],
   ["Idunnu", [78, 82, 91]],
   ["Promise", [92, 88, 95]]
]
highest_ave = -1
highest_stu = ''
for scores in data:
    name = scores[0]
    marks= scores[1]
    average_score = sum(marks)/len(marks)
print(average_score)

if average_score > highest_ave:
    highest_ave = average_score
    highest_stu = name
print(f'The student with the highest average is {name}') 

# 3)You have a dictionary of products: products = {
#   "Laptop": {"price": 3500, "stock": 4},
#   "Phone": {"price": 2500, "stock": 10},
#   "Headphones": {"price": 500, "stock": 25}
# }
# Write code to:
# Print the name of the most expensive product.
# Calculate and print the total inventory value (price × stock for all products). 

products = {
  "Laptop": {"price": 3500, "stock": 4},
 "Phone": {"price": 2500, "stock": 10},
 "Headphones": {"price": 500, "stock": 25}
 }
highest_price = -1
expensive_product = ''

for item, detail in products.items():
    if detail['price'] > highest_price:
        highest_price = detail['price']
        expensive_product = item
print (f'The most expensive product is {expensive_product}')

#For total inventory
total_inventory = 0
for detail in products.values() :
    total_inventory += detail['price'] * detail['stock']   
print(f'Total inventory value = {total_inventory}')        
        
# 4)Three football teams register players:teamA = {"Ayo", "Grace", "Promise"}
# teamB = {"Promise", "Jessica", "Idunnu"}
# teamC = {"Idunnu", "Grace", "Tunde"}
# Find students who are in all three teams.
# Find students who are in exactly two teams.       

# A        
teamA = {"Ayo", "Grace", "Promise"}
teamB = {"Promise", "Jessica", "Idunnu"}
teamC = {"Idunnu", "Grace", "Tunde"}

print(teamA & teamB & teamC)

# B
# intersection1 = print (teamA & teamB)
# intersection2 = print (teamB & teamC)
# intersection3 = print (teamA & teamC)

people_in_two_teams = (teamA & teamB | teamB & teamC | teamA & teamC ) - (teamA & teamB & teamC)
print(f'Students who are in exactly two teams are : {people_in_two_teams}')        
        
        
        
        
        
        
        
        
        
        
     
    