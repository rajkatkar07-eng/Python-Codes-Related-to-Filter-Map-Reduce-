Data = [3,4,5,6,7,8,9]
Checkeven = lambda No: No%2==0

FData = list(filter(Checkeven,Data))
print(FData)