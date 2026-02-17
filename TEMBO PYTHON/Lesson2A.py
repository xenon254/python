# Lists
items=['Honda','Nissan','Surf','Mazda','Volkswagen']
print(items)

# accessing list item by index
print(items[2])
print(items[3])

# slicing
print(items[2:6])

# print upto index 4
print(items[:4])

# list are mutable: can be updated

items.append("BMW")
print(items)

# insert Toyota at index 2
items.insert(2,"Toyota")
print(items)
items.insert(3,"RAV4")
print(items)
items.remove(("Mazda"))
print(items)