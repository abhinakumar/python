# num1=int(input("Enter a number: "))
# num2=int(input("Enter another number: "))
# try:
#     result=num1/num2
#     print(result)
# except ZeroDivisionError as err:
#     # print("Division by zero")
#     print(err)
#     print(type(err))
#     exit()
# print("bye")
"""
Base Eception:
exception
system exit
keybord entrupt
genrator exit
baseException group

"""
from logging import exception

try:
    fh=open('txt.txt','w')
    fh.write('hello world')
    fh.close()
except Exception:
    print('exception')

finally:
    print('finally')
    fh.close()