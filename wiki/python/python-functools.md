# Python functools

> Sources: FuncMage Chronicles project document, Unknown; Real Python (John Sturtz), 2026-10-11; Guvi (Vishalini Devarajan), 2026-07-07; Real Python (Geir Arne Hjelle), 2026-09-01
> Raw: [funcmage-functional-programming.md](../../raw/python/funcmage-functional-programming.md); [2026-10-11-functional-programming-in-python-when-and-how-to-use-it.md](../../raw/python/2026-10-11-functional-programming-in-python-when-and-how-to-use-it.md); [2026-07-07-functools-deep-dive-lru-cache-reduce-partial.md](../../raw/python/2026-07-07-functools-deep-dive-lru-cache-reduce-partial.md); [2026-09-01-primer-on-python-decorators.md](../../raw/python/2026-09-01-primer-on-python-decorators.md)
> Updated: 2026-12-16

## Overview

The `functools` module is Python's standard-library toolbox for working with functions as first-class objects: it provides `lru_cache`, `reduce`, `partial`, `wraps`, `singledispatch`, and more. The FuncMage document calls these "ancient artifacts" and devotes Exercise 3 (the Ancient Library) to them.

## lru_cache: automatic memoisation

`lru_cache` is a decorator that caches a function's results by argument. Repeated calls with the same arguments return the cached result instantly instead of recomputing — memoisation:

```python
from functools import lru_cache

@lru_cache(maxsize=None)
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

print(fibonacci(50))  # Instant, despite exponential recursion
```

Without it, `fibonacci(50)` makes over 2^50 recursive calls; with it, each unique `n` is computed once.

- `fibonacci.cache_info()` returns `CacheInfo(hits=48, misses=51, maxsize=None, currsize=51)`; `fibonacci.cache_clear()` empties the cache.
- `maxsize=None` means unlimited caching; a numeric `maxsize` enables Least Recently Used eviction. The default is `maxsize=128`, and `@functools.cache` is equivalent to `maxsize=None`.
- Arguments must be **hashable**: lists, dicts, and sets raise `TypeError` (convert to `tuple`/`frozenset` first).

## reduce: cumulative computation

`functools.reduce(<f>, <iterable>[, <initializer>])` applies a two-argument function cumulatively, folding an iterable into one value:

```python
from functools import reduce

numbers = [1, 2, 3, 4, 5]
reduce(lambda acc, x: acc + x, numbers)              # 15
reduce(lambda acc, x: acc if acc > x else x, numbers)  # 5
```

The optional initializer seeds the accumulator and protects against empty iterables:

```python
reduce(lambda acc, w: acc + " " + w, ["Python", "is", "fun"], "Sentence:")
# "Sentence: Python is fun"
reduce(lambda a, b: a + b, [])     # TypeError: reduce() of empty sequence
reduce(lambda a, b: a + b, [], 0)  # 0
```

`reduce()` is a generalized higher-order function: because the result can be any object, `map()` and `filter()` can be implemented in terms of it. Guido van Rossum disliked `reduce()` enough that it was removed from the built-ins in Python 3 and moved to `functools`; `sum()`, `max()`, `min()`, `math.factorial()`, and comprehensions usually express the same intent more clearly and quickly. Reserve `reduce()` for accumulation logic that no built-in covers.

## partial: pre-filling arguments

`partial` produces a new function with some arguments already bound (partial application):

```python
from functools import partial

def power(base, exponent):
    return base ** exponent

square = partial(power, exponent=2)
cube   = partial(power, exponent=3)
square(5)  # 25
cube(5)    # 125
```

It shines when an API expects a callback with a fixed signature but you need to smuggle in extra context:

```python
def log_message(level, message):
    print(f"[{level}] {message}")

log_error = partial(log_message, "ERROR")
log_info  = partial(log_message, "INFO")
log_error("Database connection failed")  # [ERROR] Database connection failed
```

## wraps: preserving metadata

A decorator's wrapper replaces the original function, losing its name and docstring: `greet.__name__` becomes `'wrapper'` and `greet.__doc__` becomes `None`. Adding `@wraps(func)` to the wrapper restores `'greet'` and the original docstring. Always use it — debuggers, documentation generators, and test frameworks rely on that introspection.

## singledispatch: type-based overloading

`singledispatch` overloads a function on the type of its first argument:

```python
from functools import singledispatch

@singledispatch
def describe(value):
    return f"Generic value: {value}"

@describe.register(int)
def _(value):
    return f"Integer: {value} (even={value % 2 == 0})"

@describe.register(str)
def _(value):
    return f'String of length {len(value)}: "{value}"'

describe(42)       # Integer: 42 (even=True)
describe("hello")  # String of length 5: "hello"
```

It's widely used in serialisation libraries, formatters, and visitor-pattern implementations.

## Quick reference

| Function | Purpose | Common use case |
| --- | --- | --- |
| `lru_cache` | Caches function results by argument | Speeding up recursive or expensive pure functions |
| `reduce` | Cumulative fold over an iterable | Custom accumulations not covered by sum/max/min |
| `partial` | Pre-fills function arguments | Creating specialised versions of general functions |
| `wraps` | Preserves metadata in decorators | Writing correct, introspectable decorators |
| `singledispatch` | Type-based function overloading | Generic functions with type-specific behaviour |
| `cmp_to_key` | Converts old-style comparator to key | Migrating legacy comparison functions for `sort()` |
| `total_ordering` | Fills in comparison methods from one | Defining custom classes with full ordering support |

## Common mistakes

1. **Mutable arguments to `lru_cache`** — lists/dicts/sets are unhashable; convert to tuples/frozensets or don't cache those functions.
2. **Forgetting `@wraps`** in decorators — breaks `help()`, debuggers, and test frameworks.
3. **Reaching for `reduce` when a built-in exists** — `sum(numbers)` beats `reduce(lambda a, b: a + b, numbers)` in readability and speed.
4. **`lru_cache` on methods** — results are keyed on `self`, keeping instances alive as long as the cache holds them; clear the cache or consider `cachetools` in long-running apps.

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

## Reflection questions from the sources

- How does `functools.reduce` enable powerful data aggregation?
- What are the performance benefits of memoization with `lru_cache`?
- What is the difference between `reduce` and `sum` in Python?

## See Also

- [Functional Programming in Python](functional-programming-in-python.md)
- [Python Higher-Order Functions](python-higher-order-functions.md)
- [Python Decorators](python-decorators.md)
- [Python Closures and Lexical Scoping](python-closures-and-lexical-scoping.md)
