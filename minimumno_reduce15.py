from functools import reduce
Data=[]
Minimum = lambda A,B: A if A<B else B

A = int(input("Enter first no"))
B = int(input("Enter second no"))
C = int(input("Enter third no"))

Data.append(A)
Data.append(B)
Data.append(C)

RData= reduce(Minimum,Data)
print(RData)