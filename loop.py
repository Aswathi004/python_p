color=["red","green","blue"]
for x in color:
    print(x)
 #loop using range()
thislist = ["red","black","blue"]
for i in range(len(thislist)):
 print(thislist[i])
#while loop
thislist = ["red","black","blue"]
i=0
while i < len(thislist):
   print(thislist[i])
   i=i+1
   #comperhension
thislist = ["red","black","blue"]
newlist=[x for x in thislist if "e" in x]
print(newlist)
fruits =["chikku","kiwi","mango","orange"]
newlist=[]
for x in fruits:
    if "i" in x:
        newlist.append(x)
print(newlist)
fruits =["chikku","kiwi","mango","orange"]
fruits.sort(reverse=True)
print(fruits)
#copy list
fruits =["chikku","kiwi","mango","orange"]
mylist = fruits.copy()
print(mylist)
#to print even number of the list
num=[1,2,3,4,5,6]
mylist=[x for x in num if x%2!=0]
print(mylist)


