import re
import sys
import os
from typing import Any
import nbformat as nbf
from pathlib import Path


# Detect blocks ```lang ... ```
CODE_BLOCK_RE = re.compile(r'```(\w+)?\s*\n(.*?)```', re.DOTALL)


def md_to_notebook(md_text: str):
    nb = nbf.v4.new_notebook()
    cells: list[Any] = []

    pos = 0

    for match in CODE_BLOCK_RE.finditer(md_text):
        start, end = match.span()
        lang = match.group(1)
        code = match.group(2)

        # Markdown before of block
        text = md_text[pos:start].strip()
        if text:
            cells.append(nbf.v4.new_markdown_cell(text))

        # Code
        if lang == 'python' or lang is None:
            cells.append(nbf.v4.new_code_cell(code))
        else:
            cells.append(nbf.v4.new_markdown_cell(f"```{lang or ''}\n{code}\n```"))

        pos = end

    # resto final
    tail = md_text[pos:].strip()
    if tail:
        cells.append(nbf.v4.new_markdown_cell(tail))

    nb['cells'] = cells

    # metadata min correct 4Jupyter
    nb['metadata'] = {
        'kernelspec': {
            'name': 'python3',
            'display_name': 'Python 3'
        },
        'language_info': {
            'name': 'python'
        }
    }

    return nb


def convert_file(md_path: Path):
    try:
        with open(md_path, 'r', encoding='utf-8') as f:
            md_text = f.read()

        nb = md_to_notebook(md_text)

        ipynb_path = md_path.with_suffix('.ipynb')

        with open(ipynb_path, 'w', encoding='utf-8') as f:
            nbf.write(nb, f)

        print(f"[OK] {md_path.name} -> {ipynb_path.name}")

    except Exception as e:
        print(f'[ERROR] {md_path.name}: {e}')


def convert_folder(folder: str):
    path = Path(folder)

    if not path.exists():
        print(f'[ERROR] Folder does not exist: {folder}')
        sys.exit(1)

    md_files : list[Path] = list(path.glob('*.md'))

    if not md_files:
        print('[INFO] No .md files found')
        return

    for md_file in md_files:
        convert_file(md_file)


if __name__ == '__main__':

    if len(sys.argv) != 2:
        print('Usage: md2ipynb_brc <folder>')
        sys.exit(1)

    target_folder : str = sys.argv[1]

    convert_folder(target_folder)