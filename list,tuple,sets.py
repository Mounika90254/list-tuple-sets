Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#list[]:immutable
a=[2,4.5,"mounika",4+5j,True,False]
print(a)
[2, 4.5, 'mounika', (4+5j), True, False]
type(a)
<class 'list'>
b=8.9
type(b)
<class 'float'>
c=[8.9]
type(c)
<class 'list'>

#Anything mentionedin square bracekts will be named as list


#append()
#It means to add
a=["Python","Java","c"]
a.append("ml")
a
['Python', 'Java', 'c', 'ml']
a.append("dsa")
a
['Python', 'Java', 'c', 'ml', 'dsa']
a.append(["aiml","qc"])
a
['Python', 'Java', 'c', 'ml', 'dsa', ['aiml', 'qc']]
#Anything which is added morethan 1 is denoted in a speacial list in square brackets

#Extend:Adds more than 2 words(string)into the list
a=["python","ml","c"."c++"]
SyntaxError: invalid syntax
a=["python","ml","c","c++"]
a,extend(["Qc","ai"])
Traceback (most recent call last):
  File "<pyshell#26>", line 1, in <module>
    a,extend(["Qc","ai"])
NameError: name 'extend' is not defined
a=["python","ml","c","c++"]
a.extend(["Qc","ai"])
SyntaxError: multiple statements found while compiling a single statement
a=["python","ml","c++"]
a.extend(["C","qc"])
a
['python', 'ml', 'c++', 'C', 'qc']


#Insert-used to add specific string at specific location.
a=["Apple","banana","mango"]
a.insert(1,"Jackfruit")
a
['Apple', 'Jackfruit', 'banana', 'mango']




#Index:starts the position from 0
#to know the position of each word.
a=["Black","red","blue","white"]
a.index("blue")
2


#Copy()-copies the list used previously instead of ctrl+c we can use copy()
a.copy()
['Black', 'red', 'blue', 'white']
c=a.copy()
c
['Black', 'red', 'blue', 'white']


#Clear()-Empties the list and prints the empty list.
a.clear()
a
[]
b.append["Mounika"]
Traceback (most recent call last):
  File "<pyshell#56>", line 1, in <module>
    b.append["Mounika"]
AttributeError: 'float' object has no attribute 'append'



#Sort():Sorts the string in ascending if numbers and alphabetical order if letters
a=["c","ml","ai","dsa"]
a.sort()
a
['ai', 'c', 'dsa', 'ml']
b=[7,5,6,2,9,0]
b.sort()
b
[0, 2, 5, 6, 7, 9]



c=["ml",0,"qc"]
a.sort()
c.sort()
Traceback (most recent call last):
  File "<pyshell#72>", line 1, in <module>
    c.sort()
TypeError: '<' not supported between instances of 'int' and 'str'


#reverse()-prints the list in reverse.
a=["ml","qc","ai"]
a.reverse()
a
['ai', 'qc', 'ml']

b=[3,4,5,6,7]
b.reverse()
b
[7, 6, 5, 4, 3]
b=a.copy()
b
['ai', 'qc', 'ml']


#pop()-to delete the list
a=["hi","hello","how","are","you"]
a.pop()
'you'
a
['hi', 'hello', 'how', 'are']

#it deletes the last one if you dont give the position num

a.pop("Hello")
Traceback (most recent call last):
  File "<pyshell#94>", line 1, in <module>
    a.pop("Hello")
TypeError: 'str' object cannot be interpreted as an integer
#it cant delete the word when given, you should only give the position.

#it cant delete the word when given, you should only give the position.


a.pop(1)
'hello'
a
['hi', 'how', 'are']

#remove()-removes the specific word
a.remove("hi")
a
['how', 'are']
a.pop()
'are'
a
['how']
a.clear()
a
[]


#length():counts the num of alphabets if given in string,    counts number of words in list if given in []
a=["python"]
len(a)
1
a="python"
len(a)
6


#count()->counts the repeated words in list/string.
a=["c","c++","java","c++","python"]
a.count("c")
1
a.count("c++")
2




#Tuple()-it means its in round braces()
#Immutable
a=(4,5.6,"Hello",5+7j,True,False)
a.type()
Traceback (most recent call last):
  File "<pyshell#130>", line 1, in <module>
    a.type()
AttributeError: 'tuple' object has no attribute 'type'
type(a)
<class 'tuple'>
print(a)
(4, 5.6, 'Hello', (5+7j), True, False)
len(a)
6
a.count(True)
1
a.index(5+7j)
3

#Sets{}-Semi mutable,unorder,removes duplicate  values
a={3,4.5,"Hello!",4+7j,True,False}
print(a)
{False, True, 3, 4.5, (4+7j), 'Hello!'}
type(a)
<class 'set'>

b={1,2,3,4,5}
print(b)
{1, 2, 3, 4, 5}
type(b)
<class 'set'>


#Issubset()
a={1,2,3,4,5}
b={4,5}
b.issubset(a)
True
a.issubset(a)
True

a={4,5,6}
b={5}
a.issuperset(b)
True
b.issuperset(a)
False


#Union-merging of 2 sets is called union
a={3,4,5,6}
b={4,5,6,7,8,9}
a.union(b)
{3, 4, 5, 6, 7, 8, 9}



#Intersection()-common values are printed.
a={2,3,4,5,6,7,8}
b={1,2,3,8,9}
a.intersection(b)
{8, 2, 3}


#Update()-adds/merges the both strings.
a={2,3,4,5,6}
b={5,6,7,8}
a.update(b)
a
{2, 3, 4, 5, 6, 7, 8}
b
{8, 5, 6, 7}



#Difference()-removes the values which are same from both sets and prints the remaining sets
a={2,3,4,5,6,7,8}
b={7,8,9,10,11,12}
a.difference(b)
{2, 3, 4, 5, 6}
b.difference(a)
{9, 10, 11, 12}


#Symmetric difference()-Removes the same values from the sets nd prints the remaining values.
a={2,3,4,5,6,7,8}
b={5,6,7,8,9}
a.symmetric_difference(b)
{2, 3, 4, 9}
b.symmetric_difference(a)
{2, 3, 4, 9}





#Difference-update()-same values are removed nd remaining part prints
a={2,3,4,5,6,7}
b={8,9,2,3,4}
a.difference_update(b)
a
{5, 6, 7}
a
{5, 6, 7}
b.update()
b.update(a)
b
{2, 3, 4, 5, 6, 7, 8, 9}


#Symmetric difference update()-
a={3,4,5,6,7,8}
b={6,7,8,9,10,11}
a.symmetric_difference(b)
{3, 4, 5, 9, 10, 11}


#intersection_update():
a={10,20,30,40,50,60}
b={40,50,60,70,80,90}
a.intersection_update(b)
a
{40, 50, 60}
b.intersection_update(a)
b
{40, 50, 60}



#pop()-removes the first element
a={5,6,7,8,9}
a.pop()
5
a.remove(7)
a
{6, 8, 9}
a
{6, 8, 9}
#remove-specific value in the set is removed


#discard-remove
a={5,6,7,8,9}
>>> a.discard(9)
>>> a
{5, 6, 7, 8}
>>> 
>>> #set has no attribute count,index-because set doesnt spare repeated values and its not in order(index).
>>> 
>>> 
>>> #disjoint()-should not match the values from the both sets is called disjoint.
>>> a={4,5,6,7,8}
>>> b={1,2,3}
>>> a.isdisjoint(b)
True
>>> 
>>> a={1,2,3,4,5,6}
>>> b={2,3,4,5,6}
>>> a.isdisjoint(b)
False
>>> 

>>> 
>>> #Clear():clears the entire set.
>>> a={5,6,7,8}
>>> a.clear()
>>> a
set()
>>> 
>>> b=set()
>>> b.add(10)
>>> b
{10}
>>> 
>>> 

>>> #copy()-copies set
>>> a={6,7}
>>> a.copy()
{6, 7}
>>> a
{6, 7}
