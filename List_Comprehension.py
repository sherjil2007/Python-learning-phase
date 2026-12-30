# List Comprehension

list_a = [1,2,3,4,5,6,7,8,9,10]
list_b = []

for x in list_a:
    list_b.append(x**2)
print(list_b)    


# this is List Comprehension now using one line code and upper on is long way to square a numbers in list.
print("x"*50)

list_c = [x**2 for x in list_a]
print(list_c)

print("x"*50)


# now doing on strings List Comprehension.

name = []
for letters in 'syed sherjil shah':
    name.append(letters)
print(name)    

print("x"*50)

name2=[letters for letters in 'syed sherjil shah']
print(name2)

print("x"*50)

# Condition in List Comprehension
even = []
for x in range(20):
    if x%2==0:
        even.append(x)
print(even)       

print("x"*50)

even2 =[x for x in range(20) if x%2==0]
print(even2)

print("x"*50)

# Nested FOR and IF in List Comprehension
list = []
a = [1,2,3,4,5]
b = [6,7,8,9,10]
for x in [1,2,3,4,5]:
    for y in [6,7,8,9,10]:
        list.append(x*y)
print(list)     

print("x"*50)

list2= [x*y for x in [1,2,3,4,5] for y in [6,7,8,9,10] ]
print(list2)

print("x"*50)