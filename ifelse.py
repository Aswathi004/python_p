thisdict = {
    "brand": "local",
    "model": "old",
    "year": "2005"

}
print(thisdict)
thisdict = {
    "brand": "local",
    "model": "old",
    "year": "2005"

}
print(thisdict.values())

thisdict = {
    "brand": "local",
    "model": "old",
    "year": "2005"

}
print(type(thisdict))
thisdict = {
    "brand": "local",
    "model": "old",
    "year": "2005"
}
thisdict["color"]="white"
print(thisdict)
thisdict = {
    "brand": "local",
    "model": "old",
    "year": "2005",
    "color":"white"
}
thisdict.pop("year")
print(thisdict)
#loop
thisdict = {
    "brand": "local",
    "model": "old",
    "year": "2005",
    "color":"white"
}
for x in thisdict:
  print(thisdict[x])
  #loop
thisdict = {
    "brand": "local",
    "model": "old",
    "year": "2005",
    "color":"white"
}
for x,y in thisdict.items():
  print(x,y)

pack =8
match pack:
 case 1:
   print("it has only 3 pieces")
 case 3:
   print("only nine pieces")
 case 4:
   print("it has 12 pieces")
 case _:
   print("better is to buy nothing")
pack=8
match pack:
 case 1|2|3|4|5:
    print("pack is affordable")
 case 6|7|8:
    print("pack is too expensive")