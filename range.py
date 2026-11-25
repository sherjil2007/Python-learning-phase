# hard way to create list . below progarms are hard when there is larger number of valves so it become harder to create manually so we use range.
# my_list = [1,2,3,4,5,6,7,8,9,10]
# odd = [1,3,5,7,9]
# even = [2,4,6,8,10]
# print(my_list)
# print(odd)
# print(even)
#----------------------------------------------------------------------------------------

# lsit = print(list(range(1000)))
# odd = print(list(range(1,100,2)))
# even = print(list(range(0,100,2)))

number=list(range(1000))
odd=list(range(1,100,2))
even=list(range(0,100,2))

print(number[23])  # it show the index of the list on 23 index
print(odd[19])
print(even[12])
print(even.index(39))
print(odd.index(24))
