# Boolean Datatype

print(type(True))
print(type(False))

# Comparison Operators in Boolean Datatype

# 1.  ==   equal
# 2.  !=    unequal
# 3.  <     less
# 4.  >     greater
# 5.  <=    less than or equal to
# 6.  >=    greater than or equal

print(1==1)
print(1!=1)
print(2<4)
print(4>6)
print(2<=7)
print(6>=6)

a=3
b=5
print(a==b)
print(a!=b)
print(a<b)
print(a>b)
print(a<=b)
print(a>=b)
#==========================================================

print(f'a==b is {a==b}')
print(f'a!=b is {a!=b}')
print(f'a<b is {a<b}')
print(f'a>b is {a>b}')
print(f'a<=b is {a<=b}')
print(f'a>=b is {a>=b}')


# Logical Operators in Boolean Datatype

# 1. and
# 2. or

c = (1>5)
d = (2<5)
print(c)
print(d)
print(c and d)
print(c or d)


#  Identity Operators in Boolean Datatype

# 1.is
# 2.is not

shah = 5
khan = 5
print(shah is khan)
print(shah is not khan)
print(id(shah))
print(id(khan))

umar=[1,2,3,444,555,6776,12]
talha=["sherjil", "maaz"]
print(id(umar))
print(id(talha))
print(umar is talha)
print(umar is not talha)
print(umar)
print(talha)


#  Membership Operators in Boolean Datatype

# 1. in
# 2. not in
intro = "(hello everyone my is syed sherjil shah. i am 21 years old and living in kunju township.) "
word = 'sherjil'
print(f'{word} is availible in {intro}')

abc = [1,2,3,4,5,6,7,8,9,10]
xyz = 11

print(xyz not in abc) # it will print true cause 11 is not in abc.
print(xyz in abc)   # it will print  false cause 11 is not in abc.
