myList = [10,20,30,"Araf","Toqi"];
print("before modifing");
for list in myList:
    print(list);

print("after modifing");
myList[3] = 40;
myList[4] = 50;
for list in myList:
    print(list);


myList.append(100);
myList.reverse();
print(myList);
myList.sort();
print(myList);