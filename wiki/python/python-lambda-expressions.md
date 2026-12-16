# Python Lambda Expressions

> Sources: FuncMage Chronicles project document, Unknown; Real Python (Andre Burgaud), 2026-12-11
> Raw: [funcmage-functional-programming.md](../../raw/python/funcmage-functional-programming.md); [2026-12-11-how-to-use-python-lambda-functions.md](../../raw/python/2026-12-11-how-to-use-python-lambda-functions.md)
> Updated: 2026-12-16

## Overview

A Python lambda is a small anonymous function written as a single expression with the `lambda` keyword. It takes any number of arguments, returns the value of its expression, and compiles to the same kind of function object as a function defined with `def`. Lambdas trace back to lambda calculus, formalized by Alonzo Church in the 1930s; Python adopted `lambda` (along with `map()`, `filter()`, and `reduce()`) in January 1994.

## Syntax

```
lambda <parameter_list>: <expression>
```

- `lambda` is the introducing keyword, `<parameter_list>` an optional comma-separated list of parameter names, and `<expression>` the return value.
- The value of a lambda expression is a callable function object, as confirmed by `callable()`.
- A **bound variable** is an argument to the lambda; a **free variable** is not bound and may come from the enclosing scope.
- Arguments work exactly as in `def` functions: positional, keyword, `*args`, `**kwargs`, and keyword-only arguments.
- The body must be a single expression. Statements like `return`, `pass`, `assert`, or `raise` raise a `SyntaxError`, and type annotations are not supported.
- Conditional *expressions* are allowed (`lambda x: "even" if x % 2 == 0 else "odd"`), unlike conditional statements.
- It can be immediately invoked (IIFE): `(lambda x: x + 1)(2)`.
- Implicit tuple packing doesn't work; parenthesize the tuple: `(lambda x: (x, x ** 2, x ** 3))(3)`.
- Inside an f-string, a lambda must be wrapped in parentheses.
- A lambda has its own local namespace; it can read global variables but not modify them.

## Lambda vs. regular functions

Under the surface, almost nothing differs: `dis` shows the same bytecode for `lambda x, y: x + y` and a one-line `def add(x, y)`. The observable difference is naming: the lambda appears as `<lambda>` in tracebacks, which makes debugging exceptions harder than with a named function.

PEP 8's stance: "Always use a def statement instead of an assignment statement that binds a lambda expression directly to an identifier." Binding a lambda to a name also triggers flake8 error E731. A lambda is best reserved for short, throwaway logic passed inline to another function.

## Appropriate uses

- **Key functions** for `sort()`, `sorted()`, `min()`, `max()`, and `heapq.nlargest()`/`nsmallest()`.
- **Classic functional constructs**: `map()`, `filter()`, and `functools.reduce()`.
- **UI callbacks** (e.g., a Tkinter button command), quick REPL experiments, `timeit()` timing calls, and monkey patching in tests (e.g., replacing `secrets.token_hex` with a deterministic lambda).

Alternatives to `map()`/`filter()` with lambdas are often more Pythonic: list comprehensions and generator expressions read better and avoid the `list()` wrapper.

## Lambdas as closures and evaluation time

A lambda can be a closure just like a normal nested function. A frequent gotcha: lambdas created in a loop all see the *final* loop value, because free variables are looked up when the lambda is called, not when it's defined. Two fixes bind the value at definition time:

```python
funcs.append(lambda n=n: print(n))   # default-argument idiom
```

or a factory function that takes the value as a parameter and returns the lambda.

## Testing lambdas

Lambdas are testable with `unittest` and `doctest` like regular functions. A named lambda has no docstring syntax, but you can assign one via `__doc__` for doctest.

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

## Reflection questions from the sources

- How do lambda expressions make code more concise?
- When should you use a lambda versus a regular function definition?
- Why does PEP 8 discourage assigning a lambda to a variable?
- Can a Python lambda contain multiple statements or lines?
- Why do lambdas created in a loop all return the same value?

## See Also

- [Functional Programming in Python](functional-programming-in-python.md)
- [Python Higher-Order Functions](python-higher-order-functions.md)
- [Python Closures and Lexical Scoping](python-closures-and-lexical-scoping.md)
