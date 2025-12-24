""" #Reverse a string using a for loop.
N = "Pyhton"
rev_N = ""
for i in range(len(N)-1,-1,-1):
    rev_N = N[i]+rev_N
    print(rev_N) """

#Reverse a string using a for loop.
N = "Pyhton"
rev_N = ""

for i in range(len(N)-1, -1, -1):
    rev_N += N[i]
    print(rev_N)
    
print("".join("Pyhton"[i] for i in range(len("Pyhton")-1, -1, -1)))
