# dictionary
person={
    'first_name':'John',
    'last_name':'Doe',
    'age':25,
    'favorite_colors':['blue','green'],
    'salary':50000
}
print(person)

print(person['age'])
print(person['salary'])

person['age']=34
print(person)

# new key and value
person['passport']="B986A"
print(person)

# removing an item from dictionary
del person['last_name']
print(person)