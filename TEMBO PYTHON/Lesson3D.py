marks=int(input('Write student marks'))
if marks>=0 and marks<=31:
    print('below average')
elif marks>=31 and marks<=50:
    print('Average')
elif marks>=51 and marks<=70:
    print('Above average')
elif marks>=71 and marks<=100:
    print('Exellent')
else:
    print('Invalid marks')
