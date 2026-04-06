def caculater():
    num1=int(input("type the first number "))
    sign=input("type the sign")
    num2=int(input("type the second number "))
 
    if sign=="+":
        val= num1+num2
        print("the answer is " , val)
    elif sign=="-":
        val= num1-num2
        print("the answer is ", val)
    elif sign=="*":
        val= num1*num2
        print("the answer is ", val)
    elif sign=="/":
        val= num1/num2
        print("the answer is ", val)
    elif sign=="^":
        val= num1**num2
        print("the answer is ", val)
    else :
        print("please enter the number correctly")
    
caculater()