#USER DEFINED FUNCTION

# def message():
#     print("hello ritesh")
# message()





# def login():                                                          #CALLED FUNCTION
#     username = input("enter the password: ")
#     password = input("enter the password: ")
#     if username == password:
#         print("Login successfully")
#     else:
#         print("Wrong credentials")
# login()                                                              #CALLING FUNCTION






# def add():
#     val1 = int(input("enter the value of val1: "))
#     val2 = int(input("enter the value of val2: "))
#     a = val1+val2
#     # print(a)
#     return a
# result = add()
# print('result: ', result)







# def add():
#     val1 = int(input("enter the value of val1: "))
#     val2 = int(input("enter the value of val2: "))
#     a = val1+val2
#     s = val1-val2
#     d = val1/val2
#     m = val1*val2
#     return a, s, d, m
# result = add()
# print('add=  ', result[0])
# print('sub=  ', result[1])
# print('div=  ', result[2])
# print('mul=  ', result[3])










# def f(i, values = []):
#     values.append(i)
#     print(values)
# f(1)
# f(2)
# f(3)








# arr = [[1,2,3,4], [4,5,6,7], [8,9,10,11], [12,13,14,15]]
# for i in range(0,4):
#     print(arr[i].pop())                                                          #POP() REMOVES THE FIRST ELEMENT MEANS LAST NO. 4 IF WE WRITE IN COLUMN IT IS 4, 3, 2, 1










# data = [[[1,2], [3,4]], [[5,6],[7,8]]]
# def fun(m):
#     v = m[0][0]
#     for row in m:
#         for element in row:
#             if v < element : v = element
#     return v
# print (fun(data[0]))




# def fun(value, values):
#     var = 1
#     values[0] = 44
# t=3
# v=[1, 2, 3]
# fun(t,v)
# print(t, v[0])










# fruit = {}
# def addone(index):
#     if index in fruit:
#         fruit[index] += 1
#     else:
#         fruit[index] = 1
# addone("Apple")
# addone("Banana")
# addone("apple")
# print(fruit)
# print(len(fruit))





# def info(firstname, lastname):
#     print('First name= ', firstname)
#     print('Last name= ', lastname)
# info('Ritesh', 'Kumar')





# def fun(fname, lname):
#     print('Hi', fname)
#     print('Hi', lname)
# fun(fname="Ritesh", lname="kumar")
# fun(lname="kumar", fname="Ritesh")









# def fun(fname, lname):
#     print('Hi', fname)
#     print('Hi', lname)
# fname= input('enter fname: ')
# lname= input('enter lname: ')
# fun(fname, lname)










# def cityname(city = 'Nagpur'):
#     print("city name: ", city)
# cityname('Mumbai')
# cityname('Delhi')
# cityname()









# def cityname(*name):
#     print(name)

# cityname('mumbai', 'delhi', 'pune', 'patna')








# def rev_str(s):
#     print(s[::-1])
# rev_str('Ritesh')






# def check_palimdrome(s):
#     if s == s[::-1]:
#         print("palindrome")
#     else:
#         print ('not palindrome')
# s = input("enter the string: ")
# check_palimdrome(s)







# def count(s):
#     vowels = 0
#     consonants = 0
#     for word in s:
#         if word in "aeiouAEIOU":
#             vowels += 1
#         else:
#             consonants += 1
#     print("vowel: ", vowels)
#     print("consonants: ", consonants)
# s = input("enter the word: ")
# count(s)











# def is_anagram(s1, s2):
#     if sorted(s1) == sorted(s2):
#         print("Strings are Anagrams")
#     else:
#         print("Strings are NOT Anagrams")
# s1 = input("Enter first string: ")
# s2 = input("Enter second string: ")
# is_anagram(s1, s2)








# s = input("Enter the string: ")
# sub = input("Enter the substring: ")

# count = s.count(sub)
# print("Occurrence:", count)
#==================================OR========================================


# s = input("Enter the string: ")
# sub = input("Enter the substring: ")

# count = 0
# for i in range(len(s) - len(sub) + 1):
#     if s[i:i+len(sub)] == sub:
#         count += 1

# print("Occurrence:", count)








# def count(string):
#     count = 0
#     for char in  string:
#         if char == " ":
#             count += 1
#     return count + 1
# text = input('enter a string: ')
# print(count(text))











# def reverse_words(s):
#     words = s.split()          
#     words.reverse()            
#     return " ".join(words)    
# text = input("Enter a string: ")
# print(reverse_words(text))












