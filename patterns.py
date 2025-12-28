# n = int(input("enter the no of rows: "))
# for i in range(1, n+1):
#     for j in range(1, n+1):
#         print(i, end = " ")
#     print()




# n = int(input("enter the no of rows: "))
# for i in range(1, n+1):
#     for j in range(1, n+1):
#         print(chr(64+i), end = " ")
#     print()




# n = int(input("enter the no of rows: "))
# for i in range(1, n+1):
#     for j in range(1, n+1):
#         print(n+1-i, end = " ")
#     print()








# n = int(input("enter the no of rows: "))
# for i in range(1, n+1):
#     for j in range(1, n+1):
#         print(n-1+i, end = " ")
#     print()




# n = int(input("enter the no of rows: "))
# for i in range(1, n+1):
#     for j in range(1, i+1):
#         print("*", end = " ")
#     print()






# n = int(input("enter the no of rows: "))
# for i in range(1, n+1):
#     for j in range(1, n-i+1):
#         print("*", end = " ")
#     print()







# n = int(input("enter the no of rows: "))
# for i in range(1, n+1):
#     for j in range(1, i+1):
#         print(chr(64+i), end = " ")
#     print()






# n = int(input("enter the no of rows: "))
# for i in range(1, n+1):
#     for j in range(1, n+2-i):
#         print(chr(64+i), end = " ")
#     print()












# n = int(input("enter the no of rows: "))
# for i in range(1, n+1):
#     for j in range(1, n+2-i):
#         print(chr(65+n-i), end = " ")
#     print()










# n = int(input("enter the no of rows: "))
# for i in range(1, n+1):
#     print(" "*(n-i), end = " ")
#     for j in range(1, i+1):
#         print("*", end = " ")
#     print()









# n = int(input("enter the no of rows: "))
# for i in range(1, n+1):
#     print(" "*(n-i), end = " ")
#     for j in range(1, i+1):
#         print(j, end = " ")
#     print()












# n = int(input("enter the no of rows: "))
# for i in range(1, n+1):
#     print(" "*(n-i), end = " ")
#     for j in range(1, i+1):
#         print(chr(64+j), end = " ")
#     print()











# n = int(input("enter the no of rows: "))
# for i in range(1, n+1):
#     print(" "*(n-i), end = " ")
#     for j in range(1, i+1):
#         print(i, end = " ")
#     print()










n = int(input("enter the no of rows: "))
for i in range(1, n+1):
    print(" "*(n-i), end = " ")
    for j in range(1, i):
        print(i-j, end = " ")
    for k in range(0,i):
        print(k, end=" ")
    print()