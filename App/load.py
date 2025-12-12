import json
from pathlib import Path
import pdb

def extract_content(myScanPath, base_dir="."):
    with open(myScanPath) as s:
        paths = json.load(s)
    data = []
    base_path = Path(base_dir)
    for _ in paths:
        full_path = base_path / _
        if full_path.is_dir():
            data.append(
                {
                    "type": "directory",
                    "path": str(full_path),
                }
            )
        elif full_path.is_file():
            with open(full_path) as c:
                content = c.read()
            data.append(
                {
                    "type": "file",
                    "path": str(full_path),
                    "content": content
                }
            )
    return data

def chat(path):
    with open(f"./chats/{path}") as f:
        chat = json.load(f)
        return chat
