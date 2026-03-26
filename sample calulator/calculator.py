print("Hi,Welcomr to Calculator")
def Calculator():
    value1=float(input("Enter first number:"))
    value2=float(input("Enter second number:"))
    operation=input("Enter operation,+,-,*,/,//,%:")
    if operation=='+':
        print(f"your anaswer is: {value1+value2}")
    elif operation=='-':
        print(f"your answer is:{value1+value2}")
    elif operation=='*':
        print(f"your answer is:{value1+value2}")
    elif operation=='/':
        print(f"your answer is: {value1+value2}")
    elif operation=='//':
        print(f"your answer is: {value1+value2}")
    elif operation=='%':
        print(f"your answer is: {value1+value2}")
Calculator()