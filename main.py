# examples of how to call functions

# valid operators
operatorChoises = ["add","sub","mult","div","sqrt"]
operator = input("select the operator to use (add, sub, mult, div, sqrt):\n")

# make sure operator is valid to be used
if operator in operatorChoises:
    #operator is valid
    A = float(input("please input first operator: "))
    if operator == "sqrt":
        print("sqrt of " + str(A) +  " is " + str(sqrt(A)))
    else:
        B = float(input("please input second operator: "))
        if operator == "add":
            print(str(A) + " + " + str(B) +  " = " + str(add(A,B)))
        if operator == "sub":
            print(str(A) + " - " + str(B) +  " = " + str(subtract(A,B)))
        if operator == "mult":
            print(str(A) + " * " + str(B) +  " = " + str(multiply(A,B)))
        if operator == "div":
                    print(str(A) + " / " + str(B) +  " = " + str(divide(A,B)))    
else:
    print("invalid operator")