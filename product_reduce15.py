from functools import reduce
Data=[]

Product = lambda A,B :A*B


A = int(input("Enter a first No"))
B = int(input("Enter a Second No"))
C = int(input("Enter a third No"))
D = int(input("Enter a fourth No"))


Data.append(A)
Data.append(B)
Data.append(C)
Data.append(D)

RData = reduce(Product,Data)
print(RData)