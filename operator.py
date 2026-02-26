1. What will be the output of the following code?
x = [1, 2, 3]
y = x
z = [1, 2, 3]

print(x is z and x == z)


2. What is the result of this expression?
"name" in "fullname" and 5 > 2
A. True
B. False
C. "name"
D. Error




3. Consider the code below:
a = 10
b = 10

print(a is b)




4. What will this print?
items = ["apple", "banana", "grape"]

print("mango" not in items or "apple" in items)





5. What is the output?
x = True
y = False
print(not y) # True
print(x is not y and not y)


a = 10 # 
0, 1



# List example
# append, remove, sort, pop etc. 
list -> []
l = [1,2,3]
l[0] = 10

# Tuple example 
# Tuple is immutable(Cannot be changed after creation)
# count , index
tupple -> () # Data wont change
t = (1,2,3)
t[0] = 10




1. You want to store names of 10 students, and the list should allow adding/removing names anytime.
- 

*2. You want to store days of the week (Mon–Sun). They never change.

Which data type is best?** - Tuple




3. You want to store unique colors chosen by the user (no duplicates allowed).

Which data type fits this?






4. You want to store student details: name, age, grade.

Which data type should you use? - dict




5. You want to store city names from a file, but duplicates should automatically be removed.

Which data type is ideal? - Set




6. You need to store coordinates of a point (x, y), which must remain fixed.

Which data type is appropriate? - x = 10, y = 10 = [10,10]

8. You want to create a shopping cart where items can be added, removed, and sorted.

Which data type should you choose? - list



You want to map product IDs to product prices.

Which data type should be used? - {
    'a':10,
    'b':20,
    'c':30
}
productId productPrice
a           10
b           20
c           30


student = {
    "name": "Dipen",
    "age": 29,
    "skills": ["JS", "Python", "GO"]
}
student.get("name")
student.keys()
student.values()
student.items()
student.update({'age':28})
student.pop("age")
b=200
a=25
c=20
if b > a and c < a:
    print("b is greater than a")
elif b > 150:
    print("B is greater than 150")
else: 
    print("a is greater than b")



if b > a and c < a:
    print("a is greater than c atleast")

write if statements for following problem:

If the age is less than 18, simply use the pass statement (do nothing).

If the age is 18 or above, print "Eligible to vote".

i=1
while i<6:
     print(i)
     i += 1


i=0
while i<6:
    i+=1
    if i == 3:
        continue
    print(i)
 

basic syntax: 


for variable in sequence:
    # code to execute



fruits = ['apple', 'banana', 'cherry']

for fruit in fruits:
    print(fruit)
    if fruit == 'banana':
        break

for fruit in fruits:
    if fruit == 'banana':
        continue
    # dont execute this business logic if it satified the condition and continue statement if apply
    print(fruit)



Using `range()` to loop through numbers

for i in range(5): # 0 to 4
    print(i)

for i in range(1,6):
    if i == 3:
        continue #skip the rest of the loop for i = 3
    if i == 5:
        break # exit the loop when i=5
    print(i)





for i in range(1,4):
    for j in range(1,4):
        print(i,j)



*****

*
**
***
****
*****



*****
****
***
**
*

# Create a function called calculate_total_marks that:
# Takes three numbers as parameters (marks of 3 subjects)
# Calculates the total marks
# Calculates the average marks
# Returns both total and average

def calculate_total_marks(first, second, third):
    total = first + second+ third
    ave = total / 3
    return total, ave

def calculate(*numbers):
    total=0
    for i in numbers:
        total += i
    ave=total/len(numbers)
    return total, ave


Counting Down 
countdown

5 -> 4 -> 3 -> 2 -> 1

def countdown(n):
    if n==0:
        return
    print(n)
    countdown(n-1)

    

sum of numbers from 1 to n using recursion 


def sum_numbers(n):
    print(n)
    if n == 0:
        print('final zero return')
        return 0
    else:
        x = n + sum_numbers(n-1)
        print(n,x)
        return x

sum_numbers(5)

