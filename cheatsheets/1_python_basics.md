# Python basics

Types, decisions, loops, functions and files on one page.

## Variables and types

| Code | What it does |
| --- | --- |
| `name = "Ana"` | Text (str) |
| `count = 3; price = 9.99` | Whole number (int), decimal (float) |
| `is_open = True` | True or False (bool) |
| `int("42"), float("3.5"), str(7)` | Convert between types |
| `7 // 2, 7 % 2, 7 ** 2` | Divide and round down, remainder, power |

## Decisions

| Code | What it does |
| --- | --- |
| <code>if count &gt; 5:<br>&nbsp;&nbsp;&nbsp;&nbsp;print("many")<br>elif count &gt; 0:<br>&nbsp;&nbsp;&nbsp;&nbsp;print("some")<br>else:<br>&nbsp;&nbsp;&nbsp;&nbsp;print("none")</code> | Run the first branch that is true |
| `"yes" if count > 2 else "no"` | Short form |

## Loops

| Code | What it does |
| --- | --- |
| <code>for n in range(1, 4):<br>&nbsp;&nbsp;&nbsp;&nbsp;print(n)</code> | 1, 2, 3 |
| <code>for i, x in enumerate(["a", "b"], start=1):<br>&nbsp;&nbsp;&nbsp;&nbsp;print(i, x)</code> | Count while looping |
| <code>while count &gt; 0:<br>&nbsp;&nbsp;&nbsp;&nbsp;count -= 1</code> | Repeat until false |
| `[n * 2 for n in range(5) if n > 1]` | Build a list in one line |

## Functions and classes

| Code | What it does |
| --- | --- |
| <code>def add_tax(price, rate=0.08):<br>&nbsp;&nbsp;&nbsp;&nbsp;return price &#42; (1 + rate)</code> | Function with a default value |
| `sorted(["bb", "a"], key=lambda w: len(w))` | Small unnamed function |
| <code>class Dog:<br>&nbsp;&nbsp;&nbsp;&nbsp;def __init__(self, name):<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;self.name = name</code> | A class with one attribute |

## Errors and files

| Code | What it does |
| --- | --- |
| <code>try:<br>&nbsp;&nbsp;&nbsp;&nbsp;int("abc")<br>except ValueError:<br>&nbsp;&nbsp;&nbsp;&nbsp;print("not a number")</code> | Handle an error |
| <code>with open("notes.txt", "w") as f:<br>&nbsp;&nbsp;&nbsp;&nbsp;f.write("Hello")</code> | Write a file ("a" adds to the end) |
| <code>with open("notes.txt") as f:<br>&nbsp;&nbsp;&nbsp;&nbsp;text = f.read()</code> | Read a file |
