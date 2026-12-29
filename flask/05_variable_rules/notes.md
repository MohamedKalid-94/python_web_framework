# Notes: Variable Rules

Syntax: `<converter:variable_name>`

| Converter | Accepts | Python type |
|---|---|---|
| string (default) | Text without `/` | str |
| int | Positive whole numbers | int |
| float | Positive decimals | float |
| path | Text with `/` | str |
| uuid | UUID format | UUID |

The function parameter name must match the variable name in the URL.