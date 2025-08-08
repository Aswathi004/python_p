def countvowel_(text):
    vowel=0
    for char in text:
        if char.isalpha():
            if char.lower() in "aeiou":
                vowel+=1

mystring="hellooeeo"
return vowel
print(countvowel_(mystring))