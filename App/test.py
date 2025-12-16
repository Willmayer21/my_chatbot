from pathlib import Path
from collections import Counter
# with open("jojo.txt", "w") as f:
#     f.write("Hello World")
# src = Path("jojo.txt")
# dst = Path("../../test/") / src.name
# print(src)
# print(dst)
# src.replace(dst)

src = Path("zzzzto_delete.txt")
dst = Path("test_folder") / src
src.replace(dst)


print("*****************")

print(Path(".").iterdir())
jo = Path.cwd().iterdir()
for _ in jo:
    print(_)
