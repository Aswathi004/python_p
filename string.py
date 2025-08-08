print("assignig string")
print("he is a 'gentleman'")
#print an array in string
x="welcome to america"
print(x[6])
#string length
a="the word india has five letters"
print(len(a))

txt="best things in life are free!"
print("expensive" in txt)
#slicing strings
h="start index"
print(h[:8])
#negative indexing
d="rain rain go away"
print(d[-7:-2])
#modify strings
s="rain rain go away"
print(s.upper())

s="rain rain go away"
print(s.lower())
t="   come again     " 
print(t.strip())
#replace string
f="cat is super"
print(f.replace("c","h"))
#string concatenation
h="rain"
j="train"
v=h+" "+j
print(v)
#format string
age=20
txt=f"mr karthik k is {age} years old man"
print(txt)
#escape sequence
txt="rain rain\n go away\n come again\n another day"
print(txt)

txt="rain rain\\ go away\b come again\f another day"
print(txt)