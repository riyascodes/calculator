# a=int(input("enter num1:"))
# b=int(input("enter num2:"))
# print(a+b)
def add(*args):
    total=0
    for i in args:
        total+=i
    print("total is:",{total})
add(10,20,30,40,50)
    