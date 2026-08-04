# print("Hello World")




#Ask user for their name and say hello to user
#name= input("what is your name?")
#print("Hello,", name)


#Ask user for their name and say hello to user using +
#name= input("what is your name?")
#print("Hello," + name)


#Ask user for their name and say hello to user
name= input("what is your name?")
print("Hello,", end="")        #didn't override the value of end
print(name)


#format string- tells python to format stuff in the string in a special way.
name= input("what is your name?")
print(f"hello, {name}")


#remove whitespace from str
name= input("what is your name?")
name= name.strip()          #remove whitespace
name= name.capitalize()      #capitalize users name
#name= name.title()        #
print("Hello," , name)

#simplify
name= input("what is your name?").strip().title()
print(f"hello, {name}")


#split users first and last name
name= input("what is your name?").strip().title()
first, last= name.split(" ")
print(f"hello, {first}")