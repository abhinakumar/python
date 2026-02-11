# nums = [10, 20, 30]
# il = iter(nums)
#
# print(next(il))
# print(next(il))
# print(next(il))
# print(il)
def f1():
    print("outer")
    def f2():
        print("inner")
    return f2()
x=f1()
print(x)
import time
time.sleep(5)