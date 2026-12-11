print("=======================================")
print("Welcome to the calculator")
print("=======================================")

a=int(input("enter first number: "))
b=int(input("enter second number: "))
operation=input("enter the operation you want to perform: ")
print("=======================================")

if operation=="add":
    print("addition:",a+b)
elif(operation=="sub"):
    print("subtraction:",a-b)
elif(operation=="div"):
    print("division:",a/b)
elif(operation=="multiply"):
    print("multiplication:",a*b)
add=a+b
sub=a-b
div=a/b
multiply=a*b
print("=======================================")
