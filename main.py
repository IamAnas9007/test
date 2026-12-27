done=(input("Enter the type of calculation u want to do: Plz type either total_addition, total_subtraction, total_mult, total_div "))
a=int(input("Enter the the first variable "))
b=int(input("Enter the second variable "))
def total_addition(a, b):
    return (a +b)
def total_subtraction(a, b):
    return(a -b)
def total_mult(a,b):
    return (a *b)
def total_div(a,b):
    return (a /b)
try ZeroDivisionError:
except ZeroDivisionError:
    if done=="total_addition":
        print(total_addition(a, b))
    elif done== "total_subtraction":
        print(total_subtraction(a, b))
    elif done== "total_mult":
        print(total_mult(a, b))
    elif done== "total_div":
        print(total_div(a, b))
    else:
        print("Syntax or value error")
