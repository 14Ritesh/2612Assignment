#SUM OF NATURAL NO. 1 TO 10===================================================
# sum = 0
# for i in range(1, 11):
#         sum += i
# print(sum)



#PROGRAM TO FIND FACTORIAL===========================================
# a = int(input("enter the no.: "))
# fact = 1
# for i in range(1, a+1):
#         fact *= i
# print(fact)





#FIBONACCI SERIES====================================================
# a = 0
# b = 1
# n = int(input("enter the length of series: "))
# for i in range(n):
#     print(a)
#     sum=a+b
#     a = b
#     b = sum



#WAP TO LCM===============================================================
# a = int(input("enter the first no: "))
# b = int(input("enter the second no: "))
# lcm = max(a, b)
# while True:
#     if lcm % a == 0 and lcm % b == 0:
#         print("LCM =", lcm)
#         break
#     lcm += 1





#WAP TO FIND HCF==========================================================
# a = int(input("enter the first no: "))
# b = int(input("enter the second no: "))
# hcf = min(a, b)
# while True:
#     if a % hcf == 0 and b % hcf == 0:
#         print("HCF =", hcf)
#         break
#     hcf -= 1








#wap to find LEAP YEAR====================================================
# a = int(input("enter the year: "))
# if (a % 4 == 0 and a % 100 != 0):
#     print("leap year")
# else:
#     print("not a leap year")










#ARMSTRONG NUMBER=========================================================
# num = int(input("enter the no.: "))
# temp = num
# sum = 0
# digit = len(str(num))
# while temp > 0:
#     r = temp % 10
#     sum += r ** digit
#     temp //= 10
# if sum == num:
#     print("armstrong no.")
# else:
#     print("Not an armstronng no.")









#PALINDROME NUMBER=======================================================
# num = int(input("Enter a number: "))
# temp = num
# rev = 0

# while temp > 0:
#     r = temp % 10
#     rev = rev * 10 + r
#     temp //= 10

# if rev == num:
#     print("Palindrome Number")
# else:
#     print("Not a Palindrome Number")











#PRIME NO=========================================================================
num = int(input("Enter a number: "))

if num <= 1:
    print("Not a Prime Number")
else:
    for i in range(2, num):
        if num % i == 0:
            print("Not a Prime Number")
            break
    else:
        print("Prime Number")

