def add (a , b):
    return a + b

def subtract (c , d):
    return c - d

def multiply (e , f):
    return e * f

def divide (g , h):
    return g / h

print(" Select any operation : ")
print(" a . Add ")
print(" b . Subtract ")
print(" c . Multiply ")
print(" d . Divide ")

choice = input ( " Please enter any a , b , c , d : ")

num1 = int(input( " Enter the first number  : "))
num2 = int(input( " Enter the second number  : "))

if choice == "a":
    print( num1 , "+" , num2 , "=" , add (num1,num2))
elif choice == "b":
    print ( num1 , "-" , num2 , "=" , subtract (num1,num2))
elif choice == "c": 
    print ( num1 , "*" , num2 , "=" , multiply (num1,num2))
elif choice == "d":
    print ( num1 , "/" , num2 , "=" , divide (num1,num2))
else:
    print (" Invalid input! ")