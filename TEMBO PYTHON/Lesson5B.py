# functions with parameters -> These are functions that require additional infomation
def greet(name):
    print('Hi',name)
    print('Good afternoon',name)

    #call the function
greet("John")
greet('Joe')

# function 2
def add(num1,num2):
    answer=num1+num2
    print('The sum of the two numbers is',answer)

add(50,60)
add(70,80)

def subtract(num1,num2,num3):
    answer=num1-num2-num3
    print('the answer is',answer)
subtract(100,90,10)


def number(weight,height):
    answer=weight/height**2
    print('The answer is',answer)
number(67.7,1.8)