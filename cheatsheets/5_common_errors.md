# Common errors and what they mean

Read the last line of the error first. The arrow above it shows where.

## Error and example

| Example | What it means |
| --- | --- |
| <code>NameError<br>print(totl)</code> | Typo, or a cell you have not run. Check the spelling, then run the cells above. |
| <code>TypeError<br>"20" + 5</code> | Types do not mix. Convert first: int("20") + 5. |
| <code>ValueError<br>int("abc")</code> | Right type, wrong content. Check the text before you convert it. |
| <code>IndexError<br>[1, 2][2]</code> | Past the end of the list. Positions start at 0. |
| <code>KeyError<br>{"a": 1}["b"]</code> | The key is not there. Use .get("b"). |
| <code>AttributeError<br>[1, 2].add(3)</code> | This type has no such method. Lists use .append(). |
| <code>ZeroDivisionError<br>5 / 0</code> | Dividing by zero. Check the value first. |
| <code>SyntaxError<br>if x == 1</code> | Python cannot read the line. Look for a missing colon, quote or bracket. |
| <code>IndentationError<br>if True:<br>print(1)</code> | Spaces do not line up. Indent the lines after a colon by 4 spaces. |
| <code>ModuleNotFoundError<br>import reqeusts</code> | Package not installed, or a typo. Use %pip install. |
| <code>FileNotFoundError<br>open("missing.csv")</code> | Wrong name or folder. Check with Path("missing.csv").exists(). |

## Still stuck?

| Example | What it means |
| --- | --- |
| `Kernel > Restart Kernel and Run All Cells` | Clears old values that can hide the problem |
| `print(type(value), value)` | Shows what you really have |
