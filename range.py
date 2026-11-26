# # hard way to create list . below progarms are hard when there is larger number of valves so  # Note explaining why manual lists are tedious for large ranges
# # it become harder to create manually so we use range.                                         # Continuation of the note introducing range()
# # my_list = [1,2,3,4,5,6,7,8,9,10]                                                            # Commented-out manual list of integers from 1 to 10
# # odd = [1,3,5,7,9]                                                                           # Commented-out manual list of odd integers from 1 to 9
# # even = [2,4,6,8,10]                                                                         # Commented-out manual list of even integers from 2 to 10
# # print(my_list)                                                                              # Commented-out print statement (would output: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
# # print(odd)                                                                                  # Commented-out print statement (would output: [1, 3, 5, 7, 9])
# # print(even)                                                                                 # Commented-out print statement (would output: [2, 4, 6, 8, 10])
# #----------------------------------------------------------------------------------------     # Visual separator line inside a comment

# # lsit = print(list(range(1000)))                                                             # Commented-out attempt (would print [0, 1, ..., 999] and assign None to lsit)
# # odd = print(list(range(1,100,2)))                                                           # Commented-out attempt (would print [1, 3, ..., 99] and assign None to odd)
# # even = print(list(range(0,100,2)))                                                          # Commented-out attempt (would print [0, 2, ..., 98] and assign None to even)

# number=list(range(1000))                                                                      # Create a list of 1,000 integers from 0 to 999
# odd=list(range(1,100,2))                                                                      # Create a list of odd integers starting at 1, step 2, up to 99
# even=list(range(0,100,2))                                                                     # Create a list of even integers starting at 0, step 2, up to 98

# print(number[23])  # Output: 23  (value at index 23 of number)
# print(odd[19])     # Output: 39  (value at index 19 of odd)
# print(even[12])    # Output: 24  (value at index 12 of even)
# print(even.index(38))  # Output: 19  (index position of value 38 in even)
# print(odd.index(25))   # Output: 12  (index position of value 25 in odd)# hard way to create list . below progarms are hard when there is larger number of valves so  # Note explaining why manual lists are tedious for large ranges
# # it become harder to create manually so we use range.                                         # Continuation of the note introducing range()
# # my_list = [1,2,3,4,5,6,7,8,9,10]                                                            # Commented-out manual list of integers from 1 to 10
# # odd = [1,3,5,7,9]                                                                           # Commented-out manual list of odd integers from 1 to 9
# # even = [2,4,6,8,10]                                                                         # Commented-out manual list of even integers from 2 to 10
# # print(my_list)                                                                              # Commented-out print statement (would output: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
# # print(odd)                                                                                  # Commented-out print statement (would output: [1, 3, 5, 7, 9])
# # print(even)                                                                                 # Commented-out print statement (would output: [2, 4, 6, 8, 10])
# #----------------------------------------------------------------------------------------     # Visual separator line inside a comment

# # lsit = print(list(range(1000)))                                                             # Commented-out attempt (would print [0, 1, ..., 999] and assign None to lsit)
# # odd = print(list(range(1,100,2)))                                                           # Commented-out attempt (would print [1, 3, ..., 99] and assign None to odd)
# # even = print(list(range(0,100,2)))                                                          # Commented-out attempt (would print [0, 2, ..., 98] and assign None to even)

# number=list(range(1000))                                                                      # Create a list of 1,000 integers from 0 to 999
# odd=list(range(1,100,2))                                                                      # Create a list of odd integers starting at 1, step 2, up to 99
# even=list(range(0,100,2))                                                                     # Create a list of even integers starting at 0, step 2, up to 98

# print(number[23])      # Output: 23  (value at index 23 of number)
# print(odd[19])         # Output: 39  (value at index 19 of odd)
# print(even[12])        # Output: 24  (value at index 12 of even)
# print(even.index(38))  # Output: 19  (index position of value 38 in even)
# print(odd.index(25))   # Output: 12  (index position of value 25 in odd)

#         # Range Exercise
list_six=range(6,10000,6)
num=int(input("Please enter the number to divide on 6.  "))
print(f'{num} can be divide by six : {num in list_six}' )