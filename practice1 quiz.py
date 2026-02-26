#Q1
sum = (1+2+3+4+5)
print("The sum is", sum)

#Q2 
N = 1
S = 0

while N <= 100:
    S = S + N
    N = N + 2

print(S)

# Q2-2
print("Enter an integer:")
n = int(input())

if n % 2 == 0:
    print("n is even")
else:
    print("n is odd")
    
# Q3-1
print("*" * 30)
print("# " * 15)

# Q4-1

name = "David Doe"
address = "1600 Wilshire Blvd #205, Los Angeles CA 90017"

print(name)
print(address)

#Q5-1

x = 1
y = 0
print(x and y)
print(x or y)
print(not x)
print(not y)

#Q6-1

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if a < b:
    print(a, b)
else:
    print(b, a)

#07-1
adult = int(input("Are you an adult? (1 for adult, 0 for minor): "))
married = int(input("Are you married? (1 for married, 0 for single): "))

if adult == 1 and married == 1:
    print("You are an adult who is married.")
elif adult == 1 and married == 0:
    print("You are an adult who is single.")
elif adult == 0 and married == 1:
    print("You are a minor who is married.")
else:
    print("You are a minor who is single.")
# Q8-1

for num in range(2, 13):
    for i in range(2, num):
        if num % i == 0:
            print(num, ": Composite number")
            break
    else:
        print(num, ": Prime number")

#Q9-1
for num in range(100, 1000):
    temp = num
    sum = 0
    while temp > 0:
        digit = temp % 10
        sum += digit ** 3
        temp //= 10
    if num == sum:
        print(num)

#10-1

l1 = ['I like', 'I love']
l2 = ['pancake.', 'kiwi juice.', 'espresso.']

for i in l1:
    for j in l2:
        print(i, j)

# Q11
person = {'Name': 'David Doe', 'Age': 26, 'Weight': 82, 'Job': 'Data scientist'}

person['Father'] = 'John Doe'

print(person)

#Q12

lst = [5, 6, 3, 9, 2, 12, 3, 8, 7]

max_index = lst.index(max(lst))

lst[max_index], lst[-1] = lst[-1], lst[max_index]

print(lst)


#Q13
a = [[1, 2], [3, 4], [5, 6]]
new_list = []

for row in a:
    for element in row:
        new_list.append(element)

print(new_list)

#Q14

maria = {'korean': 94, 'english': 91, 'mathematics': 89, 'science': 83}

average = sum(maria.values()) / len(maria)

print(average)

#Q15

import copy

school = {
    'kim': {'age': 16, 'hei': 170, 'grade': 3},
    'lee': {'age': 15, 'hei': 168, 'grade': 2},
    'choi': {'age': 14, 'hei': 173, 'grade': 1}
}

school2 = copy.deepcopy(school)

print(school is school2)   # Should be False

#Q16

scores = (
    ('Hyun', 88, 95, 90),
    ('Kang', 85, 90, 95),
    ('Park', 70, 90, 80),
    ('Hong', 90, 90, 95)
)

math_scores = []

for name, eng, math, sci in scores:
    math_scores.append(math)

average = sum(math_scores) / len(math_scores)

print(average)
