# `__repr__`, `repr()` and `!r` — Recap

## 1. `repr()`

- `repr(x)` returns a **precise, unambiguous string** that shows what `x` is.
- It’s meant for **debugging and logging**, not pretty user output.
- Convention: `repr(x)` should, when possible, look like valid Python code that could recreate `x`.

**Example.**

```python
s = "hello\nworld"

print(str(s))   # hello
                # world

print(repr(s))  # 'hello\nworld'

Here, repr(s) shows the newline as \n and includes quotes.

⸻

2. __repr__ in a class
	•	__repr__ is a special method you define to control what repr(obj) returns.
	•	If __str__ is not defined, print(obj) will also fall back to __repr__.

Example.

class Person:
    def __init__(self, name, age=None):
        self.name = name
        self.age = age

    def __repr__(self):
        return f"Person(name={self.name!r}, age={self.age!r})"


p = Person("will", 36)

print(repr(p))  # Person(name='will', age=36)
print(p)        # Person(name='will', age=36)


⸻

3. !r in f-strings
	•	In an f-string, !r means: “apply repr() to this value”.

Example.

jo = "jojo"

print(f"{jo}")    # jojo
print(f"{jo!r}")  # 'jojo'   (same as repr(jo))

Inside __repr__ you often see:

def __repr__(self):
    return f"Person(name={self.name!r}, age={self.age!r})"

This is equivalent to:

def __repr__(self):
    return "Person(name=" + repr(self.name) + ", age=" + repr(self.age) + ")"


⸻

4. How they connect
	•	__repr__ → method on the class that defines the debug representation.
	•	repr(obj) → built-in that calls obj.__repr__().
	•	!r in f-strings → syntax sugar for repr(value), which uses the value’s __repr__ if defined.

```
