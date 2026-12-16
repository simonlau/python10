# Python functools

> Sources: FuncMage Chronicles project document, Unknown; Real Python (John Sturtz), 2026-10-11
> Raw: [funcmage-functional-programming.md](../../raw/python/funcmage-functional-programming.md); [2026-10-11-functional-programming-in-python-when-and-how-to-use-it.md](../../raw/python/2026-10-11-functional-programming-in-python-when-and-how-to-use-it.md)
> Updated: 2026-12-16

## Overview

The `functools` module is Python's standard-library toolbox for functional programming: it provides `reduce`, `partial`, `lru_cache`, `singledispatch`, `wraps`, and more. The FuncMage document calls these "ancient artifacts" and devotes Exercise 3 (the Ancient Library) to them.

## reduce() in depth

`functools.reduce(<f>, <iterable>)` requires `<f>` to take exactly two arguments: it combines the first two elements, then that result with the third, and so on. An optional `<initializer>` seeds the accumulator:

```python
reduce(lambda x, y: x + y, [1, 2, 3, 4, 5])       # 15
reduce(lambda x, y: x + y, [1, 2, 3, 4, 5], 100)  # 115
```

`reduce()` is a generalized higher-order function: because the result can be any object, not just a scalar, `map()` and `filter()` can be implemented in terms of it. Guido van Rossum disliked `reduce()` enough that it was removed from the built-ins in Python 3 and moved to `functools`; `sum()`, `math.factorial()`, `max()`, and comprehensions usually express the same intent more clearly.

## Exercise 3: Ancient Library

File: `ex3/functools_artifacts.py`. Authorized: `functools`, `operator`.

### Required functions

```python
def spell_reducer(spells: list[int], operation: str) -> int
def partial_enchanter(base_enchantment: Callable) -> dict[str, Callable]
def memoized_fibonacci(n: int) -> int
def spell_dispatcher() -> Callable[[Any], str]
```

- `spell_reducer(spells, operation)` — use `functools.reduce` with `operator` functions. Support `"add"`, `"multiply"`, `"max"`, `"min"`. Empty `spells` returns 0; unknown operations must be handled as errors.
- `partial_enchanter(base_enchantment)` — given a function `(power: int, element: str, target: str) -> str`, use `functools.partial` to build 3 specialized versions, each pre-filling `power=50` and one element.
- `memoized_fibonacci(n)` — fibonacci decorated with `functools.lru_cache`; repeated calls are served from the cache. Caching can be verified through `memoized_fibonacci.cache_info()`.
- `spell_dispatcher()` — a `functools.singledispatch` dispatcher whose base handles `Any` (unknown spell type) and registers `int` (damage spell), `str` (enchantment), and `list` (multi-cast).

### Example output

```
Testing spell reducer...
Sum: 100
Product: 240000
Max: 40

Testing memoized fibonacci...
Fib(0): 0
Fib(1): 1
Fib(10): 55
Fib(15): 610

Testing spell dispatcher...
Damage spell: 42 damage
Enchantment: fireball
Multi-cast: 3 spells
Unknown spell type
```

## Reflection questions from the source

- How does `functools.reduce` enable powerful data aggregation?
- What are the performance benefits of memoization with `lru_cache`?

## See Also

- [Functional Programming in Python](functional-programming-in-python.md)
- [Python Higher-Order Functions](python-higher-order-functions.md)
- [Python Decorators](python-decorators.md)
