Data =[2,3,4,5,6,7,8]
CheckOdd = lambda No : No%2 != 0

FData = list(filter(CheckOdd,Data))
print(FData)