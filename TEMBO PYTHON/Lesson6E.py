# error handling
marks=90
try:
    answer=marks/0
except:
    print('something went wrong')
else:
    print('The answer is',answer)
finally:
    print('The try and except was successful')