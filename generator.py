# Generator
        # A generator in Python is a special type of function that
        #  produces values one at a time instead of returning all values at once.
        # Generators use the yield keyword instead of return.






# # generator 
    # def my_gen():
    #      yield 

# # normal function
    # def mygen():
    #      return


def my_gen(n:int):
    start = 1
    while start < n:
        yield start
        print(f'my range is printing {start} times')
        start+= 1
my_list = my_gen(10)
print(my_list)
for x in my_list:
    print(x)

