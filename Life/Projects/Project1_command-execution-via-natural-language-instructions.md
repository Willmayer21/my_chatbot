Natural language → JSON commands → Executor.

⸻

1. AI → JSON command format

Example input to the AI:

create a folder modules and inside create file file.md

Expected AI output:

{
"actions": [
{ "type": "create_folder", "path": "modules" },
{ "type": "create_file", "path": "modules/file.md" }
]
}

⸻

2. Layer 2 — Action Runner (loads JSON + loops)

import json

def run_actions(json_text):
data = json.loads(json_text)
for action in data["actions"]:
execute(action) # Layer 3 handles actual work

⸻

3. Layer 3 — Executor (does real filesystem operations)

import os

def execute(action):
t = action["type"]

    if t == "create_folder":
        os.makedirs(action["path"], exist_ok=True)
        print(f"Created folder: {action['path']}")

    elif t == "create_file":
        path = action["path"]
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w") as f:
            f.write("")
        print(f"Created file: {path}")

    else:
        print(f"Unknown action: {t}")

⸻

How it works together 1. User writes natural text. 2. AI converts text → structured JSON commands. 3. Layer 2 loads the JSON and iterates. 4. Layer 3 performs the actual operations on disk.

⸻
