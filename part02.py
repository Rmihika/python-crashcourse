#type casting and type conversion

#age=input("enter your age:")

#new_age=int(age)+1
#print(new_age)

#print(float(new_age))

#print(2+1.5) #implicit
#print(1+int(1.5)) #explicit

#Sum Program

#a= int(input("enter first num: "))
#b= int(input("enter second num: "))
#sum=a+b
#print("sum is :", sum)

##==STRINGS & STRING OPERATIONS==##
##in python strings are immutable i.e original strings cannot be changed.
# name="Mihika"
# grade='A'

# print(name.upper())
# print(name.lower())

# #find function
# print(name.find('h')) #returns the index of first occurrence of the character
# print(name.find('ika'))

# ##replace function
# print(name.replace("Mihika", "Ishita"))
# print(name.replace('h', 'k'))

# ##check for presence of a substring
# print('M'in name) #returns True if present else False
# print('z' in name)

##PRACTICE EXERCISE  2
# prod1=input("enter price of product 1:")
# prod2 =input("enter price of product 2:")
# prod3=input("enter price of product 3:")

# totalBillAmount=float(prod1)+float(prod2)+float(prod3)
# avgPrice= totalBillAmount/3
# print("total bill amount = ", totalBillAmount)  
# print("avg amount = ", avgPrice)

name=input("enter a superhero name")
print('S' in name)