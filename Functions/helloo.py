# def keyword is used to create functions

def hello():
    print("hello")

name= input("name?")
hello()
print(name)    




#
def hello(to="world"):
    print("hello,", to)

hello()
name= input("name?")
hello(name)     




#more standard way
def main():
    hello()
    name= input("name?")
    hello(name) 

def hello(to="world"):
    print("hello,", to)

main()    
