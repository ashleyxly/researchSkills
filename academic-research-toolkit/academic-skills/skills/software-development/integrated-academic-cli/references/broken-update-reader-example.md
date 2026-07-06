# Broken update_reader.py Example and Fix

## Problem
A script `update_reader.py` tried to replace the `translate_text` function in prcli's reader.py, but used an overly broad regex:

```python
# BROKEN PATTERN - DO NOT USE
content = re.sub(
    r'def translate_text\(.*?\):.*?(?=\n\S|\Z)',
    translation_code,
    content,
    flags=re.DOTALL
)
```

This greedy pattern matched from `def translate_text` all the way to the end of the file, deleting critical functions like `extract_text_from_pdf`.

## Solution
Use more precise code editing strategies:

### Option 1: Use `patch` tool for targeted edits
Instead of writing a custom Python script, use Hermes' `patch` tool with clear old_string and new_string sections that include enough context to be unique.

### Option 2: Use AST manipulation
For more complex changes, use Python's `ast` module to parse and modify code programmatically, avoiding regex entirely.

### Option 3: Backup files first
Always make a backup before modifying code:
```python
import shutil
shutil.copy2(reader_path, f"{reader_path}.bak")
```

## Terminal Tool Tip
Avoid `&&` chaining in `terminal` calls. Use `execute_code` for multi-step commands:

```python
import subprocess
import os

os.chdir("/target/dir")
result = subprocess.run(["git", "status"], capture_output=True, text=True)
```
