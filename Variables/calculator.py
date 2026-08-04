x= 1
y= 2
z= x+y
print(z)


# + will treat as string and didnt add no's. so we need to use int
x= input("x?")
y= input("y?")
print(x+y)

# using int
x= int(input("x?"))
y= int(input("y?"))
print(x+y)

#one line
print(int(input("x?")) + int(input("y?")))

#float
x= float(input("x?"))
y= float(input("y?"))
print(round(x+y))

#formatting like giving , for nos eg: 1,000
x= float(input("x?"))
y= float(input("y?"))
z= round(x+y)
print(f"{z:,}")          #eg: give , 1,000