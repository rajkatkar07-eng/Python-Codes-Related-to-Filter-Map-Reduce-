
from functools import reduce
Data = []
Addition = lambda A,B: A+B

A = int(input("Enter first No"))
B = int(input("enter second No"))
C = int(input("enter third No"))

Data.append(A)
Data.append(B)
Data.append(C)

RData = reduce(Addition,Data)
print(RData)