a,b=float(input("First: ")),float(input("Second: "))
op=input("+, -, * or /: ")
print(f"{a} {op} {b} = {eval(str(a)+op+str(b))}")
