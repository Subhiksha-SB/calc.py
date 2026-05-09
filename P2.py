num1=int(input("Enter number 1"))
num2=int(input("Enter number 2"))
op=input("Enter the operation to be done")
if op=="+":
    print(num1+num2)
elif op=="-":
    print(num1-num2)
elif op=="*":
    print(num1*num2)
elif op=="/":
    print(num1/num2)
elif op=="%":
    print(num1%num2)
else:
    print("invalid operator")
