def factorial(n):
  if n==1:
    return 1
  else:
        return n*factorial(n-1)
print(factorial(6))
def num_(n):
    if n%2==0:
        return "even"
    else:
            return "odd"
print(num_(6))
def countvowel_(text):
    vowel=0
    for char in text:
        if char.isalpha():
            if char.lower() in "aeiou":
                vowel+=1

mystring="hellooeeo"
print(countvowel_(mystring))