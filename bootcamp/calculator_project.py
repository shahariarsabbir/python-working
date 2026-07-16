import art


def add(n1,n2):
    return n1+n2

def subtract(n1,n2):
    return n1-n2

def multiply(n1,n2):
    return n1*n2

def divide(n1,n2):
    return n1/n2

operations = {
    "+" : add,
    "-" : subtract,
    "*" : multiply,
    "/" : divide,
}

# print(operation["*"](2,4))

def calculator():
    print(art.calculator_asci_draw)
    num1= float(input("Enter the first number: "))
    should_accumulate=True

    while should_accumulate:
        for symbols in operations:
            print(symbols)
        operation_symbol=input("Pick an operation: ")
        num2= float(input("Enter the second number: "))
        answer=operations[operation_symbol](num1,num2)
        print(f"{num1} {operation_symbol} {num2} = {answer}")

        choice=input(f"Type 'y' for continue calculating with {answer},or Type 'n' for start a new calculation : ")
        if choice == 'y':
            num1=answer
            for symbols in operations:
                print(symbols)
            operation_symbol=input("Pick an operation: ")
            num2= float(input("Enter the second number: "))
            answer=operations[operation_symbol](num1,num2)
            print(f"{num1} {operation_symbol} {num2} = {answer}")
        else:
            should_accumulate=False
            print("\n"*30)
            calculator()
        

calculator()


