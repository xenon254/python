age=int(input('Enter your age:'))
weight=float(input('Enter weight:'))

if age>=16:
    if weight>=50:
        print('You can donate blood')
    else:
        print('You are under age you cannot donate blood')
else:
    print('You are under age')