'''
class Employee:
    company='ABC'#public
    _department='HR'#protected
    __salary=5000 #private
e1=Employee()
print(e1.company)
print(e1._department)
print(Employee.__doc__)
print(e1._Employee__salary)
'''
class vichele:
    engine="v2"
    wheel=4
    def __init__(self,engine,wheel):
        self.engine=engine
        self.wheel=wheel
    def vichele_detail(self):
        return f'Engen type is {self.engine} and number of well is {self.wheel}'
class car(vichele):
    pass
c1=car("v2",4)
print(c1.vichele_detail())
