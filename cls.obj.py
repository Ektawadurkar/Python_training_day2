# class New:
#     x=10  #data mem inside class
#     def display(self):   #data mem func of clasas
#         print("Hello Python")

# obj=New()
# obj.display()
# print(obj.x)



# class NewClass:
#     def __init__(self):   #constructor declaration(Called)
#         print("Constructor always execute first")
#     def show(self):   #member function inside of class
#         print("Welcome to class level programming")

# obj=NewClass()  #creating obj
# #print(obj)
# obj.show()
# obj1=NewClass()#when we make new class it execute differently for each call




#PARAMETARIZED CONSTRUCTOR
class Hod:
    def __init__(self,name,mobile_no,email_id):  #parametarized constructor
        self.name=name
        self.email=email_id
        self.mobileno=mobile_no

    def show(self):
        print("name= ",self.name)
        print("age= ",self.email)
        print("rolno= ",self.mobileno)

obj=Hod("Arjun",2020202020,"master@gmail.com")
obj.show()