a=20
if a<1:
    print("a is negative")
elif a>1 :
    print("a is positive")
thisdict = {
    "name":"aswathi",
    "roll number":"21",
    "marks":"98%"
    }
print(thisdict)
thisdict = {
    "name":"aswathi",
    "roll number":"21",
    "marks":"98%"
    }
thisdict["age"]="20"
print(thisdict)
thisdict = {
    "name":"aswathi",
    "roll number":"21",
    "marks":"98%"
    }
for x in thisdict:
  if "marks" in x:
      print(x)
      