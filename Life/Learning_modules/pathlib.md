# Pathlib

## Website

https://realpython.com/python-pathlib/

## Cheat Sheet

```python
>>> Path.cwd()
PosixPath('/Users/philipp/Desktop/realpython')
```

Path.cwd() returns the current working directory.

---

```python
>>> Path.home()
PosixPath('/Users/philipp')
```

---

```python
>>> Path("/Users/philipp/Desktop/realpython/file.txt")
PosixPath('/Users/philipp/Desktop/realpython/file.txt')
```

This process creates a Path object. Instead of having to deal with a string, you can now work with the flexibility that pathlib offers.

---

```python
>>> print(f"You can find me here: {Path(__file__).parent}!")
```

An idiomatic way of working with the current module’s location as the path is using **file**:
The **file** attribute contains the path to the file that Python is currently importing or executing. You can pass in **file** to Path when you need to work with the path to the module itself. For example, maybe you want to get the parent directory with .parent.

---

```python
>>> Path.home()
PosixPath('/Users/williammayer')
>>> Path.home()/"Code"/"AI_PROJECT"/"My_chatbot"/"App"
PosixPath('/Users/williammayer/Code/AI_PROJECT/My_chatbot/App')
```

```python
>>> a = Path.home()
>>> b = a /"Code"/"AI_PROJECT"/"My_chatbot"/"App"
>>> b
PosixPath('/Users/williammayer/Code/AI_PROJECT/My_chatbot/App')
```

Join paths with / to create a path object

---

```python
>>> path = Path("/users/gahjelle/realpython/test.md")
>>> path
PosixPath("/users/gahjelle/realpython/test.md")

>>> path.name
'test.md'

>>> path.stem
'test'
### stem takes only the name of the file, without suffix

>>> path.suffix
'.md'

>>> path.anchor
'/'

>>> path.parent
PosixPath("/users/gahjelle/realpython")

>>> path.parent.parent
PosixPath('/users/gahjelle')

>>> path.parent.parent / f"new{path.suffix}"
PosixPath('/home/gahjelle/new.md')
```

---

```markdown
<!-- shopping_list.md -->

# Shopping List

## Fruit

- Banana
- Apple
- Peach

## Candy

- Chocolate
- Nougat Bits
```

```python
path = Path.cwd() / "shopping_list.md"
with path.open(mode="r", encoding="utf-8") as md_file:
    content = md_file.read()
    groceries = [line for line in content.splitlines() if line.startswith("*")]
print("\n".join(groceries))
```

I can use .open() on path objects

---

## Read and Write files

Pathlib methods to read and write files:

- .read_text() opens the path in text mode and returns the contents as a string.
- .write_text() opens the path and writes string data to it.
- .read_bytes() opens the path in binary mode and returns the contents as a byte string.
- .write_bytes() opens the path in binary mode and writes data to it.

These methods handles the opening and closing of the file.

```python
path = Path.cwd() / "shopping_list.md"
### use of Path.cwd() / "file_name.suffix"
content = path.read_text(encoding="utf-8")
groceries = [line for line in content.splitlines() if line.startswith("*")]
print("\n".join(groceries))
```

```python
content = Path("shopping_list.md").read_text(encoding="utf-8")
### use of Path("file_name.suffix") . Path is the current working directory
groceries = [line for line in content.splitlines() if line.startswith("*")]
print("\n".join(groceries))
```

```python
content = Path("shopping_list.md").read_text(encoding="utf-8")
groceries = [line for line in content.splitlines() if line.startswith("*")]

Path("plain_list.md").write_text("\n".join(groceries), encoding="utf-8")
### .write_text(), Python overwrites any existing files on the same path without giving you any notice.
###!!!!!!!!!###
```

## Renaming files

rename files with

- .with_stem(),
- .with_suffix(), or
- .with_name().

They return the original path but with the filename, the file extension, or both replaced.

use .replace()

```python
>>> txt_path = Path("/home/gahjelle/realpython/hello.txt")
>>> txt_path
PosixPath("/home/gahjelle/realpython/hello.txt")

>>> md_path = txt_path.with_name("goodbye.md")
### use .with_stem() for just the stem(file name)
### use .with_suffix() for just he suffix
PosixPath('/home/gahjelle/realpython/goodbye.md')

>>> txt_path.replace(md_path)
### don't forget to use .replace
```

- use .rename()

```python
### rename a file
src = Path("t_delete.txt")
src.rename("zzzzto_delete.txt")
### or
Path("old.txt").rename("new.txt")
```

## Copying files

No special method.
Do it this way:

```python
>>> source = Path("shopping_list.md")
>>> destination = source.with_stem("shopping_list_02")
### create new file name without changing extension
>>> destination.write_bytes(source.read_bytes())
### actual copying of the file takes place here above
```

## Delete files:

```python
p = Path("file.txt")
p.unlink()
### this deletes the file
```

## Move files

```python
src = Path("zzzmove424.txt")
dst = Path("../destination_folder_path") / src
src.replace(dst)
```

## Create empty files

```python
>>> filename = Path("hello.txt")
>>> filename.exists()
False

>>> filename.touch()
>>> filename.exists()
True

>>> filename.touch()
### .touch after file is created update file modification time
```

Creating an empty file with Path.touch() can be useful when you want to reserve a filename for later use, but you don’t have any content to write to it yet. For example, you may want to create an empty file to ensure that a certain filename is available, even if you don’t have content to write to it at the moment.

## .touch(exist_ok=True) / .mkdir(exist_ok=True)

exist_ok=False -> (default) **raise error** if directory already exists

exist_ok=True -> **do nothing** if directory already exists

## .iterdir()

Path.iterdir() returns an iterator over the immediate entries (files and directories) in that directory. It does not recurse.

```python
jo = Path.cwd().iterdir()
for _ in jo:
    print(_)
```

## Counting files

In the following example, you combine .iterdir() with the collections.Counter class to count how many files of each file type are in the current directory:

```python
>>> from collections import Counter
>>> Counter(path.suffix for path in Path.cwd().iterdir())
Counter({'.md': 2, '.txt': 4, '.pdf': 2, '.py': 1})
```

## **Path(".")** Vs **Path.cwd()**

- Path(".") is a relative path pointing to the "current directory"

- Path.cwd() is an absolute path object

- They behave the same when you use them to read/write files, but Path(".") keeps it relative until you call .resolve()

```python
Path(".")          # PosixPath('.')
Path(".").resolve()# PosixPath('/home/user/project')
Path.cwd()         # PosixPath('/home/user/project')
```

---

# ---**\* **I did not go in depth in what is here under** \***---

## Displaying a Directory Tree

In this example, you define a function named tree(), which will print a visual tree representing the file hierarchy, rooted at a given directory. This is useful when, for example, you want to peek into the subdirectories of a project.

To traverse the subdirectories as well, you use the .rglob() method:

```python
display_dir_tree.py
def tree(directory):
    print(f"+ {directory}")
    for path in sorted(directory.rglob("*")):
        depth = len(path.relative_to(directory).parts)
        spacer = "    " * depth
        print(f"{spacer}+ {path.name}")
```

Note that you need to know how far away from the root directory a file is located. To do this, you first use .relative_to() to represent a path relative to the root directory. Then, you use the .parts property to count the number of directories in the representation. When run, this function creates a visual tree like the following:

```python
>>> from display_dir_tree import tree
>>> tree(Path.cwd())
+ /home/gahjelle/realpython
    + directory_1
        + file_a.md
    + directory_2
        + file_a.md
        + file_b.pdf
        + file_c.py
    + file_1.txt
    + file_2.txt
```

**If you want to push this code to the next level, then you can try building a directory tree generator for the command line.**

https://realpython.com/directory-tree-generator-python/

this is the rptree_project (here above)

## Finding the Most Recently Modified File

The .iterdir(), .glob(), and .rglob() methods are great fits for generator expressions and list comprehensions. To find the most recently modified file in a directory, you can use the .stat() method to get information about the underlying files. For instance, .stat().st_mtime gives the time of last modification of a file:

```python
>>> from datetime import datetime
>>> directory = Path.cwd()
>>> time, file_path = max((f.stat().st_mtime, f) for f in directory.iterdir())
>>> print(datetime.fromtimestamp(time), file_path)
2023-03-28 19:23:56.977817 /home/gahjelle/realpython/test001.txt
```

The timestamp returned from a property like .stat().st_mtime represents seconds since January 1, 1970, also known as the epoch. If you’d prefer a different format, then you can use time.localtime or time.ctime to convert the timestamp to something more usable. If this example has sparked your curiosity, then you may want learn more about how to get and use the current time in Python.

## Creating a Unique Filename

In the last example, you’ll construct a unique numbered filename based on a template string. This can be handy when you don’t want to overwrite an existing file if it already exists:

```python
def unique_path(directory, name_pattern):
    counter = 0
    while True:
        counter += 1
        path = directory / name_pattern.format(counter)
        if not path.exists():
            return path
```

In unique_path(), you specify a pattern for the filename, with room for a counter. Then, you check the existence of the file path created by joining a directory and the filename, including a value for the counter. If it already exists, then you increase the counter and try again.

Now you can use the script above to get unique filenames:

```python
>>> from unique_path import unique_path
>>> template = "test{:03d}.txt"
>>> unique_path(Path.cwd(), template)
PosixPath("/home/gahjelle/realpython/test003.txt")
```

If the directory already contains the files test001.txt and test002.txt, then the above code will set path to test003.txt.

## In this tutorial, you’ve learned how to:

- Work with file and directory paths in Python
- Instantiate a Path object in different ways
- Use pathlib to read and write files
- Carefully copy, move, and delete files
- Manipulate paths and the underlying file system
- Pick out components of a path
