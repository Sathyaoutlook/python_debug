print('\t��Category 1: ')

print('\tQuestion-1')

# def greet(name)
# print("Hello, " + name)

def greet(name):
    print("Hello ",name)

greet("Mahesh sir")


print('\tQuestion-2')
# if x = 10:
#  print(x)

x=10
if x==10:
    print(x)

print('\tQuestion-3')
# list = [1, 2, 3
# print(list)


list = [1, 2, 3]
print(list)

print('\tQuestion-4')
# print "Hello World"
print("Hellow World")

print('\tQuestion-5')

# for i in range(5)
# print(i)

for i in range(5):
 print(i)

print('\tQuestion-6')

# def add(a, b):
# return a + b

def add(a, b):
    return a + b

print('\tQuestion-7')

# name = input('Enter name: ')
# print('Hello, ' + name)

name = input('Enter name: ')
print('Hello'+name)


print('\tQuestion-8')

# my_dict = {'a': 1, 'b': 2, 'c': 3
# print(my_dict['b'])

my_dict = {'a': 1, 'b': 2, 'c': 3}
print(my_dict['b'])


print('\tQuestion-9')


# a = 5
# b = '5'
# print(a + b)

a = 5
b = 5
print(a + b)


print('\tQuestion-10')

# def func(x, y=2, z):
#  return x + y + z

def func(x=1, y=2, z=2):
    return x + y + z

print(func())

print('\t��Category 1: ')

print('\tQuestion-11')
# def is_even(n):
# return n % 2 == 1

def is_even(n):
    return n % 2 == 0


print('\tQuestion-12')

# def factorial(n):
#  result = 1
#  for i in range(n):
#  result *= i
#  return result

def factorial(n):
 result = 1
 for i in range(n):
    result *= i+1
 return result


print(factorial(5))

print('\tQuestion-13')
# def reverse_list(lst):
# return lst.sort()


def reverse_list(lst):
    return lst[::-1]


print(reverse_list([1,5,4,3]))

print('\tQuestion-14')

# def find_max(numbers):
#  max = 0
#  for n in numbers:
#  if n > max:
#  max = n
#  return max

def find_max(numbers):
    max_val = numbers[0]
    for n in numbers:
        if n > max_val:
            max_val = n
    return max_val


print(find_max([5,10,20,50]))


print('\tQuestion-15')
# def average(numbers):
# return sum(numbers) / len(numbers) if numbers != None else 0

def average(numbers):
    return sum(numbers) / len(numbers) if numbers else 0

print(average([75,75,100]))

print('\tQuestion-16')
# for i in range(10):
#  if i == 5:
#  break
#  else:
#  continue
#  print(i)


for i in range(10):
 if i == 5:
    break
 print(i)


print('\tQuestion-17')

# a = [1, 2, 3]
# b = a
# b.append(4)
# print(a) # Expect [1, 2, 3]



a = [1, 2, 3]
b = a
b.append(4)
print(b[:3]) 


print('\tQuestion-18')
# x = 5
# def change():
#  x = 10
# change()
# print(x)



x = 5
def change():
 x = 10
 print(x)

change()
print(x)

print('\tQuestion-19')

# nums = [10, 20, 30, 40]
# print(nums.index(100))


nums = [10, 20, 30, 40]
print(nums.index(10))

print('\tQuestion-20')
# a = 0.1 + 0.2
# print(a == 0.3)

import math

a = 0.1 + 0.2
print(math.isclose(a, 0.3)) 

print('\tQuestion-21')

# print(1 / 0)

try:
    print(1 / 0)
except ZeroDivisionError:
    print("Oops! You can't divide by zero.")

print('\tQuestion-22') 

# try:
#  my_list[5]
# except:
#  print('An error occurred')


my_list=[]

try:
    my_list[5]
except:
 print('An error occurred')

print('\tQuestion-23')

# def divide(a, b):
# try:
# return a / b
# except ZeroDivisionError:
# return "Can't divide by zero"
# finally:
# return "Done"

def divide(a, b):
    try:
        return print(a / b)
    except ZeroDivisionError:
        return "Can't divide by zero"
    finally:
        return "Done"
    
print(divide(5,2))

print('\tQuestion-24')

d = {'x': 1, 'y': 2}
# print(d['z'])

try:
   print(d['z'])
except KeyError:
   print("invalid key")

print('\tQuestion-25')

# f = open('file.txt')
# print(f.read())

try:
   f = open('file.txt')
except FileNotFoundError:
   print("Files is not found")

print('\tQuestion-26')
import math
# print(math.sqrt(-1))

try:
   print(math.sqrt(-1))
except ValueError:
   print('please provide a proper value') 


print('\tQuestion-27')

a = [1, 2, 3]
# print(a[3])

try:
   print(a[3])
except IndexError:
   print('Index not found')


print('\tQuestion-28')
s = 'hello'
# print(int(s))
print(str(s))

print('\tQuestion-29')

from datetime import datetime
# print(datetime.now().strftime('%Y-%m-%d %h:%m:%s'))

try:
   print(datetime.now().strftime('%Y-%m-%d %h:%m:%s'))
except ValueError:
   print("please provide valid Value")


print('\tQuestion-30')

# int_list = list(map(int, ['1', '2', 'three', '4']))

try:
   int_list = list(map(int, ['1', '2', 'three', '4']))
except TypeError:
   print('This is type error')


print('\tQuestion-31')
# def increment(n):
# n += 1
# increment(5)
# print(n)


def increment(n):
    n += 1
    return n

result = increment(5)
print(result)


print('\tQuestion-32')

# counter = 0
# def increase():
#  global counter
#  counter += 1
# increase()
# print(counter)


counter = 0

def increase():
    global counter
    counter += 1

increase()
print(counter)  


print('\tQuestion-33')

# def append_item(item, lst=[]):
# lst.append(item)
# return lst


def append_item(item, lst=None):
    if lst is None:
        lst = []
    lst.append(item)
    return lst


print('\tQuestion-34')

# def greet(name, greeting='Hello'):
#  return greeting + name
# print(greet('John', greeting='Hi', 'Mr.'))


def greet(name, greeting='Hello'):
 return greeting + name
print(greet('John', greeting='Hi,Mr.' ))


print('\tQuestion-35')

# x = 10
# def outer():
# x = 20
# def inner():
# print(x)
# inner()
# outer()


x = 10

def outer():
    x = 20
    def inner():
        print(x)  
    inner()

outer()

print('\tQuestion-36')

# def modify_list(lst):
#  lst = lst + [1]
#  my_list = [0]
# modify_list(my_list)
# print(my_list)

def modify_list(lst):
 lst.append(1)
 
my_list = [0]
modify_list(my_list)
print(my_list)

print('\tQuestion-37')

# def test():
# return
# print('unreachable')


def test():
    return print('unreachable')

test()

print('\tQuestion-38')

# a = [1, 2, 3]
# for i in a:
#  a.remove(i)
# print(a)

a = [1, 2, 3]
for i in a[:]:
 a.remove(i)
print(a)

print('\tQuestion-39')
# def multiply(a, b):
# return a * b
# print(multiply(2))

def multiply(a, b=3):
    return a * b
print(multiply(2))

print('\tQuestion-40')
# def square(x):
#  print(x ** 2)
# result = square(4)
# print(result)



def square(x):
 return x ** 2

result = square(4)
print(result)


print('\tQuestion-41')

# my_set = set([1, 2, 3])
# print(my_set[0])  

my_set = set([1, 2, 3])
del list
my_li = list(my_set)
print(my_li[0]) 

print('\tQuestion-42')
# my_dict = {'a': 1, 'b': 2}
# print(my_dict.get('c', 'No key'))


my_dict = {'a': 1, 'b': 2}
print(my_dict.get("c", 'No key'))


print('\tQuestion-43')

# nums = [1, 2, 3, 4, 5]
# for i in range(len(nums)):
# print(nums[i + 1])

nums = [1, 2, 3, 4, 5]
for i in range(len(nums)):
    print(nums[i]+1)


print('\tQuestion-44')

# i = 0
# while i < 5:
#  print(i)


i = 0
while i < 5:
 print(i)
 i += 1
print('\tQuestion-45')

# my_tuple = (1)
# print(type(my_tuple))

my_tuple = (1,)
print(type(my_tuple)) 


print('\tQuestion-46')

# def merge_dicts(d1, d2):
#  return d1.update(d2)



def merge_dicts(d1, d2):
 return d1.update(d2)

print('\tQuestion-47')

# for i in range(3):
#     print(i)
#     if i == 5:
#         break
# else:
#     print("Loop completed without break")



for i in range(3):
    print(i)
    if i == 5:
        break
else:
    print("Loop completed without break")


print('\tQuestion-48')
# items = ['apple', 'banana', 'cherry']
# for i in range(len(items)):
#  print(items[i + 1])

items = ['apple', 'banana', 'cherry']
for i in range(len(items) - 1):
    print(items[i + 1])

print('\tQuestion-49')

# a = [1, 2, 3]
# print(a.pop(3))

a = [1, 2, 3]

print(a.pop())  

print('\tQuestion-50')

# def foo():
#  try:
#  return 1
#  finally:
#  return 2
# print(foo()



def foo():
    try:
        return 1
    finally:
        return 2

print(foo())  



















