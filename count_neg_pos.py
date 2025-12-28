list = [10,3,-2,7,-1,0,-4,6]
p_n = 0
n_n = 0
for i in list:
    if(i>=0):
        p_n += 1
    else:
        n_n += 1
print ("Positive: ", p_n, "Negative no: ", n_n)