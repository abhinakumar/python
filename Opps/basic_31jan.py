"""class MyClass:
    pass
obj1=MyClass()
print((obj1))
print(id(obj1))
"""

"""def greet():
    print("hello")
print(type(greet))
print(type(help))"""

"""
class house:
    pass
# help(house)
print(house.__dict__)
print("--------------------------")
class student:
    '''the klsf of student'''
    pass
print(student.__doc__)
"""
"""
class student:
    pass
s1=student()
s1.name="john"
s1.roll=101
print(s1.name)
print(s1.roll)
student.var=1000
print(s1.var)
"""

# instence method - An instance method is a method that works on an object (instance) of a class.

# It always uses self to access instance variables.
"""
class student:
    def studeding(self,x):
        print(id(self))
        print(x)
        return "the student study for 5 hours"
s1=student()
print(s1.studeding(10))
print(s1)
"""

class student:
    collage="LPU"
    department=['CSE','ECE','Civil']
    def __init__(self,arg1,arg2):
        self.name=arg1
        self.roll=arg2
        print("calling init")

    def studeding(self,x):
        return f"the student study for {x} minute"
s1=student("john",101)
s2=student("jill",102)
print(s1.__dict__)
print(s2.__dict__)
help(student)
print(student.__dict__)
print(student.collage)
s1.collage="IIT"
print(s1.collage)
print(s2.collage)
print(s1.__dict__)