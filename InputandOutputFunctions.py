#PYTHON PRINT STATEMENT
print("My python learning journey has begun!")
print("I want to become a python developer")

#PYTHON PRINT STATEMENT WITH END PARAMETER
print("I like to learn new things",end=" ")
print("to improve my skills and knowledge")

#PYTHON PRINT STATEMENT WITH SEPERATOR PARAMETER
print("Don't trust anyone","If you trust anyone you become an fool",sep="-")

#PYTHON PRINT STATEMNET WITH FILE PARAMETER
f=open("myfile.txt","w")
print("Python is easy to understand and implement",file=f)
f.close()

#PYTHON PRINT STATEMNET WITH FLUSH PARAMETER
print("Hello Kavya",flush='True')
print("Good Evening",flush='False')

#INPUT FUNCTION
#TAKING STRING INPUT FROM THE USER
value1=str(input("Enter the first sentence:"))
value2=str(input("Enter the second sentence:"))
value3=value1+value2
print(value3)

#TAKING INT INPUT FROM THE USER
num1=int(input("Enter the even number:"))
num2=int(input("Enter the odd number:"))
num3=int(input("Enter the prime number:"))
num4=num1-num2-num3
print(num4)

#TAKING FLOAT INPUT FROM THE USER
float_num1=float(input("Take first float number:"))
float_num2=float(input("Take second float number:"))
float_num3=float_num1*float_num2
print(float_num3)

#TAKING COMPLEX INPUT FROM THE USER
complex_value1=complex(input("Enter the value1"))
complex_value2=complex(input("Enter the value2"))
newcomplex_value=complex_value1+complex_value2
print(newcomplex_value)