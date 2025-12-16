## .rglob("\*")

rglob("\*") is a recursive glob:

- Stands for “recursive glob.”
- Walks through the directory and all its subdirectories.
  "\*"
- A wildcard pattern matching every file and folder name.
- What it returns
- A generator of Path objects for every item under that directory.

Example.

```python
from pathlib import Path

for p in Path("my_folder").rglob("*"):
    print(p)
```

This prints all files and directories inside my_folder, at any depth.

-----------\*args and \*\*kwargs in Python-----------

-----------\*args----------

def add(\*args):
result = 0
for n in args:
result += n
return result

# print(add(1, 2,3, 10))

a = (1, 2, 3)

# print(sum(a))

def add2(\*args):
return sum(args)

# print(add2(1,2,3,4))

-----------\*\*kwargs----------

def calculator(\*\*kwargs):
print(kwargs) # for k, v in kwargs.items(): # print(k) # print(v) # print("---")
print(kwargs["add"])

calculator(add=5, multiply=2)

class Car:
def **init**(self, \*\*kw):
self.model = kw["model"]
self.make = kw["make"]

my_car = Car(model="Gtr", make="Toyota")
print(my_car.model)
print(my_car.make)

# your_car = Car(make="Toyota")

# print(your_car.make)

### does not work because of kw["model"]

### --> KeyError: 'model'

class TheCar:
def **init**(self, \*\*kw):
self.model = kw.get("model")
self.make = kw.get("make")

his_car = TheCar(make="Toyota")
print(his_car.model)

# --> none... but it does not break
