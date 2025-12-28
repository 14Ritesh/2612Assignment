# def outerfunction():
#     def innerfunction():
#         print('inner block of function')
#     innerfunction()
#     print('outer block of function')
# outerfunction()






#LAMBDA FUNCTION=================================================================================

# s = lambda n:n*n
# print('the sq. of 4 is: ', s(4))
# print('the sq. of 4 is: ', s(19))






# s = lambda a,b:a-b
# print('the sub of 100, 50 is: ', s(100, 50))
# print('the sub of 100, 80 is: ', s(100, 80))





# x = lambda a : a+10
# print(x(5))




# x = lambda a,b : a*b
# print(x(5,6))







#===================================================CREATE BY USER DEFINED MODULE==========================================
def welcome(fname, lname):
    print('first name: ', fname)
    print('last name: ', lname)





def square(n):
    print(n*n)





pi = 3.145145145




def login(username, password):
    if username == password:
        print("Login successfully")
    else:
        print("Wrong credentials")


