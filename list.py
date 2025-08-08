fruits=["apple","orange"]
fruits.append("cherry")
print(fruits)
#insert an element
color=["red","green","blue"]
color.insert(2,"white")
print(color)
#remove an element
color=["red","green","blue","black"]
color.remove("green")
print(color)
#delete element
alpha=["abcd","efghi","jklmno","pqrstu","vwxyz"]
alpha.pop(4)
print(alpha)
#length of list
alpha=["abcd","efghi","jklmno","pqrstu","vwxyz"]
print(len(alpha))
#remove the list
mylist=["sun","moon","earth"]
mylist.clear()
print(mylist)
#concatenate thelist
mylist=["sun","moon","earth"]
color=["red","green","blue","black"]
mylist.extend(color)
print(mylist)

color=["red","green","blue","black"]
x=color.index("blue")
print(x)
c="red"
print(c*3)
#list index
mylist=["10","20","30","40","50"]
print(mylist[2])
#slicing the list 
mylist=[1,2,3,4,5,6,7]
print(mylist[:2])
#append the list
thelist=["apple","banana"]
thelist.append("orange")
print(thelist)
#remove the list
thelist=[10,25,30,45]
thelist.remove(25)
print(thelist)

thelist=["apple","banana","grapes"]
if "apple" in thelist:
    print("yes,'apple' is in the list")
    