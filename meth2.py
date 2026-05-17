Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#upper()
a-"codegnan"
Traceback (most recent call last):
  File "<pyshell#1>", line 1, in <module>
    a-"codegnan"
NameError: name 'a' is not defined
a="codegnan"
a.upper()
'CODEGNAN'
#lower()
b="film"
c="HELLO"
c.lower()
'hello'
d="codegnan portal"
d.capitalize()
'Codegnan portal'
d.title()
'Codegnan Portal'
a.isupper()
False
a.islower()
True
g="code gnan"
g.isalpha()
False
g.startswith(c)
False
g.endswith(n)
Traceback (most recent call last):
  File "<pyshell#16>", line 1, in <module>
    g.endswith(n)
NameError: name 'n' is not defined
g.startswith()
Traceback (most recent call last):
  File "<pyshell#17>", line 1, in <module>
    g.startswith()
TypeError: startswith expected at least 1 argument, got 0
h="23456"
h.isdigit()
True
i="sam123"
i.isalnum()
True

#split()
a="python java c c++"
a.split()
['python', 'java', 'c', 'c++']

#join()
a="vja", "vzg", "hyd"
"".join(a)
'vjavzghyd'
" ".join(a)
'vja vzg hyd'

a="python"
b="course"
print(a+b)
pythoncourse
print(a+" "+b)
python course
print(a.title()+" "+b.title())
Python Course
print((a+" "+b).title())
Python Course

#formatting
a=2
b=7
print(a+b)
9
print("the sum is:" a+b)
SyntaxError: invalid syntax. Perhaps you forgot a comma?
print("the sum is:", a+b)
the sum is: 9

#.format()
a="motu"
b="patlu"
print("hello {} hello{}".format(a,b))
hello motu hellopatlu
print("hello {} hello {}\n".format(a,b))
hello motu hello patlu

print("hello {}\nhello {}".format(a,b))
hello motu
hello patlu

#fstring
a="chota"
b="bheem"
print(f"hello {a}\nhello {b}")
hello chota
hello bheem
print(f"hello {a} hello {b}")
hello chota hello bheem
a=2
b=9
print(f"2* {2} 2 * {9}")
2* 2 2 * 9
print(f"{2*2} {2*9}")
4 18
print(f"product is :{2*2} {2*9}")
product is :4 18
print("{2*} {2*}".format(a,b))
Traceback (most recent call last):
  File "<pyshell#63>", line 1, in <module>
    print("{2*} {2*}".format(a,b))
KeyError: '2*'
print("product is:{2*2} {2*9}".format(2,9))
Traceback (most recent call last):
  File "<pyshell#64>", line 1, in <module>
    print("product is:{2*2} {2*9}".format(2,9))
KeyError: '2*2'
print("the product is {}".format(a*b))
the product is 18
>>> c=a*b
>>> print(f"product is:{c})
...       
SyntaxError: unterminated f-string literal (detected at line 1)
>>> print(f"product is:{c}")
...       
product is:18
>>> print(f"product is:{a*b}")
...       
product is:18
>>> a=int(input())
...       
a=int(input())
Traceback (most recent call last):
  File "<pyshell#70>", line 1, in <module>
    a=int(input())
ValueError: invalid literal for int() with base 10: 'a=int(input())'
>>> a=20
...       
>>> b=10
...       
>>> a,b=b,a
...       
>>> print(a,b)
...       
10 20
>>> a=20
...       
>>> b=10
...       
>>> a=temp
...       
Traceback (most recent call last):
  File "<pyshell#77>", line 1, in <module>
    a=temp
NameError: name 'temp' is not defined
