#Types of variable in python

#instance variable 
#static variable 
#class variable


#instance variable 
#instance variable create separate memorhyu for each object 


# class New:
#     def __init__(self):
#         self.a=10

# Obj1=New()
# Obj2=New()
# Obj3=New()
# Obj1.a=20
# print(Obj1.a)
# print(Obj2.a)
# print(Obj3.a)



#static variable
#it does not depend on object

# class New:
#     a=10
#     def __init__(self):
#         self.name="prashant"

# Obj1=New()
# Obj2=New()
# Obj3=New()
# New.a=50




# class College:
#     collegename= "Modern College"    #(1 memory)
#     def __init__(self): 
#         self.studentname = "prashant" #(3 separate memory)

# principal = College()
# teacher = College()
# accountant=College()

# print("principal=",principal.collegename,".....",principal.studentname)
# print("teacher=",teacher.collegename,".....",teacher.studentname)
# print("accountant=",accountant.collegename,".....",accountant.studentname)

# College.collegename="HBD"
# principal.studentname="Ashish"
# print("principal=",principal.collegename,"|",principal.studentname)
# print("teacher=",teacher.collegename,"|",teacher.studentname)
# print("accountant=",accountant.collegename,"|",accountant.studentname)


'''
where we can declare static variable ?
#inside a class but outside of method
# in a constructor by using class name
# '''

#declaring instance varialbe outside a class by using object 
class Student:
    def __init(self):  #constructor
        self.s_name="ekta"
        self.s_rollno=1001    #declaring a instance var inside a constructor

    def getdata(self):
        self.s_mb=234567854332  #declaring a instance var inside constructor

obj=Student()
obj.getdata()
del obj.s_mb
obj.s_branch="CS" #adding instance vasr in by using object
print(obj.__dict__)

