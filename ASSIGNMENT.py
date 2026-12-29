# s="Python id High level programming Language"
# print(s.lower())#python id high level programming language
# print(s.upper())#PYTHON ID HIGH LEVEL PROGRAMMING LANGUAGE
# print(s.swapcase())#pYTHON ID hIGH LEVEL PROGRAMMING lANGUAGE
# print(s.title())#Python Id High Level Programming Language
# print(s.capitalize())#Python id high level programming language

#wap to accept any on e character and check that entered character is upper case,lower case,digit
#  ,special symbol and accordibng to that disolay proper message

n=input("ENter any character")
if n.isalpha():
    print("Alphabet")
    if n.lower():
        print("lower")
    pass
elif n.isnumeric():
    print("Number")
else:
    print("Special character")
