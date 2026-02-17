for number in range(1,30):
    if number>1:
        for i in range(2,30):
            if number%i==0:
                print('')
                break
        else:
             print(number)