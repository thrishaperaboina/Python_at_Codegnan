Python 3.13.1 (tags/v3.13.1:0671451, Dec  3 2024, 19:06:28) [MSC v.1942 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
a,b,c = 10,20,30
print(a,b,c)
10 20 30
print(s)
Traceback (most recent call last):
  File "<pyshell#2>", line 1, in <module>
    print(s)
NameError: name 's' is not defined
print(a)
10
print(b)
20
print(c)
30
a,b,c=10,10,10
print(a)
10
print(b)
10
print(c)
10
a=b=c=10
print(a)
10
print(b)
10
>>> print(c)
10
>>> print(id(a))
140731801994440
>>> print(id(b))
140731801994440
>>> a,b=257,257
>>> print(id(a),id(b))
1906501574576 1906501574576
>>> a=10
>>> b=20
>>> a,b=b,a
>>> print(a)
20
>>> print(id(a))
140731801994760
>>> print(b)
10
>>> print(id(b))
140731801994440
>>> print(a,b)
20 10
