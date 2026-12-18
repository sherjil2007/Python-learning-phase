# # # Iterator and Iterable

# # # a = [1,2,3,4,5,6,7,8,9,10]
# # # b = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]
# # # ss = iter(a)
# # # print(ss) 
# # # print(next(ss))
# # # print(next(ss))
# # # print(next(ss))
# # # print(next(ss))
# # # print(next(ss))
# # # print(next(ss))
# # # print(next(ss))
# # # print(next(ss))
# # # print(next(ss))
# # # print(next(ss))


# # # now doing it on for loop

# # # for  var in a:
# # #     print(var)
    
# # # for var_a in b:
# # #     print(f' Today its my {var_a} days of learning python. ')



# # # now we can create string,range,list, etc  on loop.


# # # name = ['syed','sherjil','shah']
# # # age = 12,18,19,23

# # # for string in name:
# # #     print(f'my name is :{name}')
# # # for i in age:
# # #     print(i)    


# # # for i in range(10):
# # #     print(f'This is the {i} line.')

# # # cupboard =['shirt','cup','burger','bulb','towel','table']
# # # num = len(cupboard)
# # # print(num)

# # # for i  in range(num):
# # #     print(cupboard[i])

# # # for items in cupboard:
# # #     print(items+ ' this is cool.') 


# # # now we are going to use nested loop.


for i in range(1,11):
    print("===============")  
    print(f'This is the table of {i}')
    print("===============")   
    for j in range(1,11): 
        print(f'{i}*{j}={i*j}')


# # # # creating tables using input from the users

# num =int(input("please enter the number want to create a table for it. "))
# print("=========================")
# print(f'this is the table of {num}')
# for j in range(1,11):  
#         print(f'{num}*{j}={num*j}')
# # # print("=========================")

# # # x = tuple(list(range(10)))
# # # print(x)
# # # print("============================")

# # # for i in x:
# # #     print(i)

# # table = ['sherjil','azan','ubaid','asad','maaz','umar','zarar','abbas']
# # for index,item in enumerate(table):
# #     print(index,item)