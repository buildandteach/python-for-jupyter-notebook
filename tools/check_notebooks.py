"""Run every notebook and report the ones that fail. The files are not changed.

Usage: python tools/check_notebooks.py
Needs: pip install nbclient ipykernel, plus requirements.txt
"""
from pathlib import Path
import sys

import nbformat
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parent.parent
FOLDERS = ["notebooks", "exercises", "solutions"]

# Nobody is there to type during a check, so input() returns a ready-made answer
FAKE_INPUT = """
def input(prompt=""):
    answer = "Ana" if "name" in prompt else "36"
    print(prompt + answer)
    return answer
"""


def check(path):
    notebook = nbformat.read(path, as_version=4)
    notebook.cells.insert(0, nbformat.v4.new_code_cell(FAKE_INPUT))
    client = NotebookClient(notebook, timeout=120, resources={"metadata": {"path": str(path.parent)}})
    client.execute()

    # Cells tagged raises-exception show an error on purpose
    for cell in notebook.cells:
        if "raises-exception" in cell.metadata.get("tags", []):
            if not any(output.output_type == "error" for output in cell.outputs):
                raise AssertionError("a cell that should show an error does not")

    if path.parent.name == "solutions":
        printed = "".join(
            output.get("text", "")
            for cell in notebook.cells
            for output in cell.get("outputs", [])
            if output.output_type == "stream"
        )
        if "Correct!" not in printed or "Not yet" in printed:
            raise AssertionError("a solution does not pass its check")


paths = [path for folder in FOLDERS for path in sorted((ROOT / folder).glob("*.ipynb"))]
if not paths:
    sys.exit("No notebooks found")

failed = []
for path in paths:
    name = path.relative_to(ROOT)
    try:
        check(path)
        print("ok    ", name)
    except Exception as error:
        failed.append(name)
        print("FAILED", name, "\n", error)

print(f"{len(paths) - len(failed)} of {len(paths)} notebooks passed")
sys.exit(1 if failed else 0)
