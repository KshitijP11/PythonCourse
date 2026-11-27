myList = [10,30,20,50,40]
total = sum(myList)
print(total)
myList = sorted(myList, reverse=True)
for item in myList:
    print(item)

newRangeList = range(2,14,2)
newRangeList = sorted(newRangeList,reverse=True)
for i in newRangeList:
    print(i)
