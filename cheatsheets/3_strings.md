# Strings and f-strings

Work with text and format numbers.

## Pick and measure

| Code | What it does |
| --- | --- |
| `len(text)` | Length |
| `text[0], text[-1]` | First and last character |
| `text[0:4]` | First four characters |
| `"an" in text` | Contains? |

## Clean and change

| Code | What it does |
| --- | --- |
| `text.strip()` | Remove outer spaces |
| `text.lower(), text.upper(), text.title()` | Change case |
| `text.replace("a", "o")` | Replace |
| `text.split(",")` | Split into a list |
| `", ".join(["a", "b"])` | Join a list |
| `text.startswith("b"), text.endswith("a")` | Check the ends |
| `text.isdigit()` | Only digits? |

## f-strings

| Code | What it does |
| --- | --- |
| `f"{name} owes ${total}"` | Put values in text |
| `f"{total:.2f}"` | Two decimals: 1234.50 |
| `f"{total:,.2f}"` | Thousands: 1,234.50 |
| `f"{0.256:.1%}"` | Percent: 25.6% |
| `f"{7:03d}"` | Zeros in front: 007 |
| `f"{name:<10}\|"` | Left, 10 wide |
| `f"{name:>10}\|"` | Right, 10 wide |
| `f"{total=}"` | Name and value: total=1234.5 |

## Dates

| Code | What it does |
| --- | --- |
| `f"{day:%Y-%m-%d}"` | 2026-03-15 |
| `f"{day:%b %d, %Y}"` | Mar 15, 2026 |
| `datetime.strptime("03/15/2026", "%m/%d/%Y")` | Text to date |

## Special characters

| Code | What it does |
| --- | --- |
| `"Line one\nLine two"` | New line |
| `r"C:\new\table.csv"` | Keep backslashes (Windows paths) |
