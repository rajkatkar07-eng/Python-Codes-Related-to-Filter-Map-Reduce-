Data=[]
Division = lambda No: No % 3 == 0 and No % 5 == 0


A = int(input("Enter first No"))
B = int(input("Enter Second No"))

Data.append(A)
Data.append(B)

RData = list(filter(Division,Data))
print(RData)