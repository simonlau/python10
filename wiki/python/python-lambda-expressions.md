# Python Lambda Expressions

> Sources: FuncMage Chronicles project document, Unknown
> Raw: [funcmage-functional-programming.md](../../raw/python/funcmage-functional-programming.md)
> Updated: 2026-12-16

## Overview

Lambda expressions are Python's anonymous functions: short, inline function values created without the ceremony of a full `def` block. The FuncMage document calls them "quick incantations" for on-the-fly data transformation, and Exercise 0 (the Lambda Sanctum) requires using them for *all* transformations rather than defining named functions for simple operations.

## Exercise 0: Lambda Sanctum

File: `ex0/lambda_spells.py`. Authorized built-ins: `map`, `filter`, `sorted`, `min`, `max`, `round`, `sum`, `len`.

Rule from the document: use lambda expressions for all transformations; do not use `def` for simple one-time or easy-to-read operations.

### Required functions

```python
def artifact_sorter(artifacts: list[dict]) -> list[dict]
def power_filter(mages: list[dict], min_power: int) -> list[dict]
def spell_transformer(spells: list[str]) -> list[str]
def mage_stats(mages: list[dict]) -> dict
```

- `artifact_sorter` — sort artifacts descending by `'power'` using `sorted()` with a lambda. Artifact shape: `{'name': str, 'power': int, 'type': str}`.
- `power_filter` — keep mages with `power >= min_power` using `filter()` with a lambda. Mage shape: `{'name': str, 'power': int, 'element': str}`.
- `spell_transformer` — wrap each spell name in `*` prefix and suffix using `map()` with a lambda.
- `mage_stats` — use lambdas with `max()`/`min()` for the strongest and weakest power levels, plus the average rounded to 2 decimals; return `{'max_power': int, 'min_power': int, 'avg_power': float}`.

### Example output

```
Testing artifact sorter...
Fire Staff (92 power) comes before Crystal Orb (85 power)

Testing spell transformer...
* fireball ** heal ** shield *
```

## Reflection questions from the source

- How do lambda expressions make code more concise?
- When should you use a lambda versus a regular function definition?

## See Also

- [Functional Programming in Python](functional-programming-in-python.md)
- [Python Higher-Order Functions](python-higher-order-functions.md)
