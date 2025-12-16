## Reading in binary mode

```python
with open("data.bin", "xb") as f:
    f.write(b"abc")
```

- .read_bytes() opens the path in binary mode and returns the contents as a byte string.
- .write_bytes() opens the path in binary mode and writes data to it.

here above in the lesson on pathlib

https://realpython.com/python-pathlib/

---

in pahtlib

what is .resolve() like in the following

```python
from pathlib import Path

Path(".")          # PosixPath('.')
Path(".").resolve()# PosixPath('/home/user/project')
Path.cwd()         # PosixPath('/home/user/project')
```

## use of .glob() and .rglob()

it looks like it was use instead of pathlib in conjecture with shutil, a built-in Python module that provides high-level file operations—complementing the lower-level os and pathlib APIs.
