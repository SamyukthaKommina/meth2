Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> a=20
>>> b=10
>>> a,b=b,a
>>> print(a,b)
10 20
>>> a=a+b
>>> b=a-b
>>> a=a-b
>>> print(a,b)
20 10
>>> c=10
>>> d=20
>>> temp=c
>>> c=d
>>> d=temp
>>> print(c,d)
20 10
