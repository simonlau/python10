# Python Higher-Order Functions

> Sources: FuncMage Chronicles project document, Unknown; Real Python (Andre Burgaud), 2026-12-11; Real Python (John Sturtz), 2026-10-11; GeeksforGeeks, 2026-07-01
> Raw: [funcmage-functional-programming.md](../../raw/python/funcmage-functional-programming.md); [2026-12-11-how-to-use-python-lambda-functions.md](../../raw/python/2026-12-11-how-to-use-python-lambda-functions.md); [2026-10-11-functional-programming-in-python-when-and-how-to-use-it.md](../../raw/python/2026-10-11-functional-programming-in-python-when-and-how-to-use-it.md); [2026-07-01-higher-order-functions-in-python.md](../../raw/python/2026-07-01-higher-order-functions-in-python.md)
> Updated: 2026-12-16

## Overview

A higher-order function is a function that takes other functions as arguments, returns them, or both. The FuncMage document grounds this in Python's first-class functions: functions can be passed around, stored in variables, and transformed like any other data. Exercise 1 (the Higher Realm) builds a spell-crafting system around this idea.

## The spell contract

Every spell follows one signature:

```python
def spell(target: str, power: int) -> str
```

Example from the document:

```python
def heal(target: str, power: int) -> str:
    return f"Heal restores {target} for {power} HP"
```

## Exercise 1: Higher Realm

File: `ex1/higher_magic.py`. Authorized: `callable()`, `Callable`.

### Required functions

```python
def spell_combiner(spell1: Callable, spell2: Callable) -> Callable
def power_amplifier(base_spell: Callable, multiplier: int) -> Callable
def conditional_caster(condition: Callable, spell: Callable) -> Callable
def spell_sequence(spells: list[Callable]) -> Callable
```

- `spell_combiner` — return a new function that calls both spells with the same arguments and returns a tuple of both results.
- `power_amplifier` — return a function with the same signature as the original spell, multiplying the power before casting.
- `conditional_caster` — return a spell that only casts when the condition is true; otherwise return `"Spell fizzled"`. Condition and spell receive the same arguments.
- `spell_sequence` — return a function that casts all spells in order with the same arguments and returns a list of all results.

The document requires the program to demonstrate use and efficiency of all spell modifier functions.

### Example output

```
Testing spell combiner...
Combined spell result: Fireball hits Dragon, Heals Dragon

Testing power amplifier...
Original: 10, Amplified: 30
```

## Functions as first-class citizens

In Python, functions have the same characteristics as values like strings and numbers:

- Assign a function to a variable and call it through either name.
- Print it, put it in a list, or use it as a dictionary key.
- Pass it to another function as an argument (a **callback**), or return it from a function.

A function that takes another function as an argument or returns one is a **higher-order function**. Passing the function *object* matters: writing `outer(inner)` passes the function, while `outer(inner())` passes its return value.

## Common patterns

- **Accepting a function**: `process(func)` calls `func("python")`; `apply(func, x)` calls `func(x)`.
- **Returning a function**: `multiplier(n)` returns `lambda x: x * n`, so `double = multiplier(2)` and `triple = multiplier(3)` give `double(5) == 10` and `triple(5) == 15`. The returned lambda remembers `n` from the enclosing scope.

## Built-in higher-order functions

- `map(func, iterable)` applies `func` to every element: `list(map(lambda x: x ** 2, [1, 2, 3, 4]))` → `[1, 4, 9, 16]`.
- `filter(func, iterable)` keeps elements satisfying the condition: `list(filter(lambda x: x % 2 == 0, [1, 2, 3, 4, 5, 6]))` → `[2, 4, 6]`.
- `sorted(iterable, key=func)` orders elements by the key function: `sorted(["python", "java", "javascript"], key=len)` → `['java', 'python', 'javascript']`.

## Applications: closures and decorators

Higher-order functions underpin two common techniques:

- **Closures** — `create_counter(start)` returns `increment()`, which keeps `count` alive via `nonlocal` after the outer call ends: calls return `6`, `7`, `8` for `start=5`.
- **Decorators** — `display_message(func)` returns a `wrapper()` that runs code before and after `func()`; `@display_message` on `greet()` prints `Starting task...`, `Welcome!`, `Task completed.`

## Lambdas as higher-order functions

A lambda can itself be a higher-order function when it takes a function as an argument:

```python
high_ord_func = lambda x, func: x + func(x)
high_ord_func(2, lambda x: x * x)  # 6
```

More commonly, lambdas are the short functions *passed into* built-in higher-order functions: `map()`, `filter()`, `functools.reduce()`, and key functions like `sorted()`, `min()`, and `max()`.

## Reflection questions from the source

- How do higher-order functions enable code reuse and composition?
- What makes functions "first-class citizens" in Python?
- From which package is it recommended to use `Callable`? (`collections.abc` per the project's import rules.)
- What is the purpose of `callable()`?

## See Also

- [Functional Programming in Python](functional-programming-in-python.md)
- [Python Lambda Expressions](python-lambda-expressions.md)
- [Python Decorators](python-decorators.md)
