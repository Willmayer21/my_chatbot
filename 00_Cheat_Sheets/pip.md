pip freeze > requirements.txt

pip install -r requirements.txt


What requirements.txt is:
A text file listing all Python packages (and versions) your project needs. It allows you — or someone else — to recreate the exact same environment later.

What pip freeze > requirements.txt does:
It scans your current environment and writes every installed package with its version into requirements.txt.

What pip install -r requirements.txt does:
It installs all the packages listed in that file.
Useful when:
	•	You move the project to another computer.
	•	You reinstall your environment.
	•	Someone else clones your project.
