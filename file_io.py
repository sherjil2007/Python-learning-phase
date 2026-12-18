# # # Reading Data from Files



# # file = open('file.txt', 'r')  # Open the file in read mode
# # for line in file:
# #     if 'python' in line.lower():  # Check if the line contains the word 'python'
# #      print(line)  # Print the line in lowercase
# # file.close()

# # #==================================================================================================


# # with open('file.txt', 'r') as file:
# #     for line in file:
# #         line = file.readline()
# #         while line:
# #             if 'python' in line.lower():
# #                 print(line, end="")  # Print the line in lowercase. end="" is used to avoid adding extra newlines
# #             line = file.readline()


# #========================================================================================================


# #   Writing File

# busket = ['apple', 'banana', 'orange', 'grape']

# with open('busket.txt','w') as file:
#     for fuirt in busket:
#         print(fuirt,file=file)  # Write each fruit to the file, each on a new line
        
        
# #==============================================================================================================


# #    Appending Files        

# # append is used to add new data to the end of an existing file without overwriting its current contents.

# with open('busket.txt','a') as file:
#     for i in range(1,11):
#         for j in range(1,11):
#             print(f"{i} times {j} is  equal to {i*j}",file=file)  # Append multiplication table to the file 


with open('busket.txt','w') as file:
    for i in range(1,11):
        for j in range(1,11):
            print(range, file=file)
            print("my name is syed sherjil shah.")