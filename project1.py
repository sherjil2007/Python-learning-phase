# Now project Time

#    Your program should:
# 1. Ask for the student's name.
# 2. Ask for the student's age.
# 3. Ask for the student's class.
# 4. Ask for marks in three subjects.
# 5. Calculate total marks.
# 6. Calculate average marks.
# 7. Calculate percentage.
# 8. Display all information in a well-formatted output.


name = input("please enter your name: ")
age =  int(input("please enter your age: "))
class_name = input("your current class name: ")
a = int(input("marks in first subject: "))
b = int(input("marks in second subject: "))
c = int(input("marks in third subject: "))
total = a+b+c
average = (total)/3
percentage = ((total/300)*100)
(print(f'Total marks = {total}'))
int(print(f'Average = {average}'))
int( print(f'Percentage = {percentage}%'))


