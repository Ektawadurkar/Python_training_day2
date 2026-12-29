#how many types of arguments we pass in function 
#1.positional
#2.kwargs
#3.default
#4.variable length argument/variasble number of arguments



#1.positional arguments
# def information(firstName,lastName):
#     print(firstName)
#     print(lastName)
# information("prashant","jha")


#2.keyWord argument

# def information(firstName,lastName):
#     print(firstName)
#     print(lastName)

# firstName='prashant'
# lastname='jha'
# information(firstName, lastname)

#3.default argument

# def cityName(city="Amravati"):
#     print(city)

# cityName("Mumbai")
# cityName()



#4. variable length argument/variasble number of arguments
# def cityName(*name):
#     print(name)

# cityName('Pune','Nagpur','Nashik','goa','Amravati')


#wap to enter day name it weekend or working day

# day=input("Enter day: ")
# n=day.lower()
# if n=="saturday" or n== "Sunday":
#     print("Weekends")
# else:
#     print("Week day")


#wap for chsnge calculation with respect to total amount
Amount=int(input("Please enter amt for wothdraw:"))
print("100 notes",Amount//100)
print("50 notes",(Amount%100)//50)
print("20 notes",((Amount%100)%50)//20)
print("10 notes",(((Amount//100)%50)%20)//10)
print("5 notes",((((Amount%100)%50)%20)%10)//5)
print("2 notes",(((((Amount%100)%50)%20)%10)%5)//2)
print("1 notes",((((((Amount%100)%50)%20)%10)%5)%2)//1)