Data = []
CountEven = lambda No: No%2==0

A = int(input("Enter a first No"))
B = int(input("Enter a Second No"))
C = int(input("Enter a third No"))
D = int(input("Enter a fourth No"))

Data.append(A)
Data.append(B)
Data.append(C)
Data.append(D)

FData = list(filter(CountEven,Data))
print(len(FData))