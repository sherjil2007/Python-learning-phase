# while loop 




# x=1
# while x<10:
#     print(f'Current value of x: {x}')
#     x+=1
# else:
#     print('Loop has ended.')

# ===================================================================================
# excersise

# name = "syeds8he6rj4ilsha5h"

# i = 0
# while i < len(name):
#     if name[i] == ('8', '6', '5', '4'):
#         print(f'Found a number at index {i}: {name[i]}')
#         i += 1
#         continue
#     print(f'Current character at index {i}: {name[i]}')
#     i += 1
# print(len(name))    



# ====================================================================================

# Jungle Rescuer Challenge


out = ['updown']
select = input("please select a direction (up, down, left, right): ")

while select not in out:
    print("Invalid direction. Please try again.")
    select = input("please select a direction (up, down, left, right): ")
    if select == out:
        print("You have successfully navigated the jungle and found your way out!")
        break
    else:
        print("You are still lost in the jungle. Keep trying!")