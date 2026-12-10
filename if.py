# If statment 

name = input("hello, please enter your name. ")
marks = int(input("please enter your marks out of 500: "))
passing_marks =350

if marks > passing_marks:
    print(f'congratulations Mr.{name} you have passed the exam.')
    
elif marks==passing_marks:
    print(f'Mr.{name} please contact with your teacher cause you are on boderline.') 
    
else:
    print("Please try again ")
    
print(f'best luck Mr.{name}')
        

 