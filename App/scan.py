# rptree.py
"""This module provides RP Tree main module."""

import os
import pathlib
import json
import pdb

IGNORED = [
    "__pycache__",
    ".git",
    "node_modules",
    ".DS_Store",
    ".env",
    ".vscode"
    ]

PIPE = "│"
ELBOW = "└──"
TEE = "├──"
PIPE_PREFIX = "│   "
SPACE_PREFIX = "    "

class DirectoryTree:
    def __init__(self, root_dir):
        self._generator = _TreeGenerator(root_dir)

    def generate(self):
        tree, paths = self._generator.build_tree()
        for entry in tree:
            print(entry)
        return paths

class _TreeGenerator:
    def __init__(self, root_dir):
        self._root_dir = pathlib.Path(root_dir)
        self._tree = []
        self._tree_paths = []

    def build_tree(self):
        self._tree_head()
        self._tree_body(self._root_dir)
        return [self._tree, self._tree_paths]

    def _tree_head(self):
        self._tree.append(f"{self._root_dir}{os.sep}")
        self._tree.append(PIPE)

    def _tree_body(self, directory, prefix=""):
        entries = directory.iterdir()
        entries = sorted(entries, key=lambda entry: entry.is_file())
        entries_count = len(entries)
        for index, entry in enumerate(entries):
            if entry.name in IGNORED:
                continue
            connector = ELBOW if index == entries_count - 1 else TEE
            if entry.is_dir():
                self._add_directory(
                    entry, index, entries_count, prefix, connector
                )
            else: self._add_file(entry, prefix, connector)

    def _add_directory(
        self, directory, index, entries_count, prefix, connector
    ):
        self._tree.append(f"{prefix}{connector} {directory.name}{os.sep}")
        self._tree_paths.append(str(directory.relative_to(self._root_dir)))

        if index != entries_count - 1:
            prefix += PIPE_PREFIX
        else:
            prefix += SPACE_PREFIX
        self._tree_body(
            directory=directory,
            prefix=prefix,
        )
        self._tree.append(prefix.rstrip())

    def _add_file(self, file, prefix, connector):
        self._tree.append(f"{prefix}{connector} {file.name}")
        self._tree_paths.append(str(file.relative_to(self._root_dir)))

def main(path):
    tree = DirectoryTree(path)
    paths = tree.generate()
    return paths
