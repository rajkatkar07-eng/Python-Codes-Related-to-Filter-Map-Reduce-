Data = []
CheckLength = lambda str : len(str) > 5

A= str(input("Enter first word"))
B= str(input("Enter second word"))
C= str(input("Enter Third word"))

Data.append(A)
Data.append(B)
Data.append(C)
FData = list(filter(CheckLength,Data))
print(FData) 