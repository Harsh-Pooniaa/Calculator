#simple calculator 
print("welcome to my calculator")
print(" enter 1 for addition")
print(" enter 2 for subtraction")
print(" enter 3 for multiplication")
print(" enter 4 for division")
value = int(input("value"))

if(value in  [1,2,3,4]):
    num1= int(input("enter your number"))
    num2 = int(input("enter your number"))
    if(value == 1):
        ans = num1 + num2
    elif(value == 2):
        ans = num1 - num2
    elif(value == 3):
        ans = num1 *num2
    elif(value  == 4):
        ans = num1 // num2
else:
    print("you enter wrong input")

print("the result of calculations is {}".format(ans))
