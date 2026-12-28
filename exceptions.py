try : 
    firstnum = int(input("Enter first number : "))
    secondnum = int(input("Enter second number : "))
    print( firstnum / secondnum)
except ZeroDivisionError : 
    print("Division by zero  is error!!")
except ValueError : 
    print("Enter valid number")
except : 
    print("Wrong Input")
else : 
    print("No exceptions ")
finally : 
    print("This wll execute no matter what")