# Lists, dictionaries, sets and tuples

How to pick one, and how to use it.

## Which one?

| Code | What it does |
| --- | --- |
| `[1, 2, 2]` | List: in order, can change, repeats allowed |
| `{"Ana": 34}` | Dictionary: look up a value by its key |
| `(3, 5)` | Tuple: in order, cannot change |
| `{1, 2, 3}` | Set: no repeats, no fixed order |

## Lists

| Code | What it does |
| --- | --- |
| `items[0], items[-1]` | First and last |
| `items[0:2]` | First two |
| `items.append("d")` | Add to the end |
| `items.insert(0, "z")` | Add at a position |
| `items.remove("b")` | Remove by value |
| `items.pop()` | Remove and return the last |
| `sorted(items)` | New sorted list |
| `items.copy()` | Separate copy |

## Dictionaries

| Code | What it does |
| --- | --- |
| `ages["Ana"]` | Get a value (error if missing) |
| `ages.get("Zoe", 0)` | Get a value or a default |
| `ages["Cy"] = 41` | Add or change |
| `del ages["Ben"]` | Remove |
| <code>for name, age in ages.items():<br>&nbsp;&nbsp;&nbsp;&nbsp;print(name, age)</code> | Loop over keys and values |
| `"Ana" in ages` | Is the key there? |

## Sets

| Code | What it does |
| --- | --- |
| `a \| b` | In either |
| `a & b` | In both |
| `a - b` | Only in a |
| `set(items)` | Remove repeats from a list |
| `set()` | Empty set ({} is a dictionary) |

## Tuples

| Code | What it does |
| --- | --- |
| `x, y = (3, 5)` | Unpack |
| `(5,)` | One item needs a comma |
