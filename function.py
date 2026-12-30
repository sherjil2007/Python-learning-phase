# # # # # # # functions

# # # # # # # there are 6 things in a function def functions name input block of code return output  and outpput valve.


# # # # # # def my_function(output):
# # # # # #     something or block of code
# # # # # #     return output

# # # # # # def add(a):
# # # # # #     c = a + 6
# # # # # #     return c
# # # # # # c = add(0)
# # # # # # print(c)

# # # # # # def name_function(name, surname):
# # # # # #     print("Hello " + name + " do you know me! " )
# # # # # #     print("How are you doing? " + surname)
# # # # # # name_function("syed","sherjil")

# # # # # # Star_args parameters

# # # # # # def function(*args):
# # # # # #     print(args[0])
# # # # # #     print(args[1])
# # # # # #     print(args[2])
# # # # # #     print(args[3])
# # # # # #     print(args[4])
# # # # # #     print(args[5])

# # # # # # function("syed", "sherjil", "john", "jane", 44,34)



# # # # # #       Key Word Arguments


# # # # # # def greeting(**kwarg): 
# # # # # #     print(kwarg)
# # # # # #     for key,value in kwarg.items():
# # # # # #         print(f'{key}: {value}')
# # # # # # a = {"fname": "syed", "mname": "sherjil", "surname": "shah"}
# # # # # # greeting(**a)


# # # # # #        Local Scope in Function
# # # # #     # local scope is a variable that is defined inside a function and can only be accessed within that function. 
# # # # #     # It is not accessible outside the function.
    
    
 
# # # # def local_variable(variable):
# # # #     x = 1
# # # #     print(x)
# # # # print(local_variable)

# # # # # print(x) # here x is not defined
    
    
# # # # # #       Gobal scope in function
# # # # # # global scope is a variable that can be accesed from everywhere.


# # # # clothes ="dirty_clothes"

# # # # def washingmachine(clean_clothes):
# # # #     global clothes
# # # #     clothes = clean_clothes
# # # #     print(clothes)
# # # # print(clothes)    
# # # # washingmachine('clean clothes')
# # # # print(clothes)

# # # #           non Local key


# # # def washingmachine():
# # #     clothes = "clean but wet"
# # #     def drymachine():
# # #         nonlocal clothes
# # #         clothes = "clean and dry"
# # #         print(clothes)
# # #     drymachine()
# # #     print(clothes)        
# # # washingmachine()          



# # #       Recursive Function

# # def factorial(n):

# #     if n <= 1:
# #         return 1

# #     else:
# #         return n * factorial(n-1)


# # num = int(input("Enter a number: "))

# # result = factorial(num)

# # print(f"The factorial of {num} is {result}")


# #           Os Read file and folder Exercise 1 using Walk Generator


# import os
# a= os.walk('C:\python')
# for roots,direct,files, in a:
#     for i in direct:
#         print(i)
#         for j in roots:
#             print(j) 
#     if '.py' in files:
#         print(i)
#     # print(i)

    