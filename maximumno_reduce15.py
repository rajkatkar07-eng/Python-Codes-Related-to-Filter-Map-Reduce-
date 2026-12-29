
from functools import reduce
Data = []
Maximum = lambda A,B : A if A>B else B

A = int(input("Enter first No"))
B = int(input("Enter second no"))
C = int(input("Enter third No"))

Data.append(A)
Data.append(B)
Data.append(C)

RData = reduce(Maximum,Data)
print(RData)