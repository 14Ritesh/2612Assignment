# d = {"name":"Alice", "Age":30}
# key = "name"
# print(d[key])

# #=========OR=========

# d = {"name":"Alice", "Age":30}
# key = "name"
# value = d.get(key)
# print(value)





# d = {"name":"Alice", "Age":30}
# key = "Age"
# d.pop(key)
# print(d)







#COUNT THE FREQUENCY OF ELEMENTS IN A LIST USING A DICTIONARY
list = [1,2,2,3,4,3,5]
dict = {}
for i in list:
    if i in dict:
        dict[i] += 1
    else:
        dict[i] = 1
print(dict)