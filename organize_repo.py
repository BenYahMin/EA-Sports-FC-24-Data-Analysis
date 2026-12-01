import os
import shutil
import subprocess

DIRS = [
    "data/raw",
    "data/processed",
    "src",
    "docs",
    "outputs"
]

# search whether there is a way to avoid all these duplicate lines of code
MOVES = {
    "female_eda.py": "src/female_datasets_eda.py",
    "female_hidden_gems.py": "src/female_hidden_gems.py",

    "attributes_comparison.py": "outputs/physical_technical_eda.py",
    "male_eda.py": "src/male_datasets_eda.py"

}

# wanna deal with duplicates too
DUPLICATES = []

def run_git(cmd):
    for d in DIRS:
        os.makedirs(d, exist_ok=True)