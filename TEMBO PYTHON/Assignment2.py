grossincome=int(input('Enter Gross Income:'))
if grossincome>0 and grossincome<5999:
    print('Your monthly contribution is Ksh150.00')
elif grossincome>6000 and grossincome<7999:
    print('Your monthly contribution is Ksh300.00') 
elif grossincome>8000 and grossincome<11999:
    print('Your monthly contribution is Ksh400.00')
elif grossincome>12000 and grossincome<14999:
    print('Your monthly contribution is KSh500.00')
elif grossincome>15000 and grossincome<19999:
    print('Your monthly contribution is KSh600.00')
elif grossincome>20000 and grossincome<24999:
    print('Your monthly contribution is Ksh750.00')
elif grossincome>25000 and grossincome<29999:
    print('Your monthly conrtribution is Ksh850.00')
elif grossincome>30000 and grossincome<49999:
    print('Your monthly contribution is Ksh1,000.00')
elif grossincome>50000 and grossincome<99999:
    print('Your monthly contribution is Ksh1,500.00')
elif grossincome>100000:
    print('Your monthly contribution is Ksh2,000.00')
else:
    print('Invalid gross income')

