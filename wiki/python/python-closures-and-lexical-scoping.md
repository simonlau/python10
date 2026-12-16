# Python Closures and Lexical Scoping

> Sources: FuncMage Chronicles project document, Unknown; Real Python (Andre Burgaud), 2026-12-11; GeeksforGeeks, 2026-07-01
> Raw: [funcmage-functional-programming.md](../../raw/python/funcmage-functional-programming.md); [2026-12-11-how-to-use-python-lambda-functions.md](../../raw/python/2026-12-11-how-to-use-python-lambda-functions.md); [2026-07-01-higher-order-functions-in-python.md](../../raw/python/2026-07-01-higher-order-functions-in-python.md)
> Updated: 2026-12-16

## Overview

Lexical scoping means a function resolves names from the environment where it was *defined*, not where it is called. A closure is a function that captures variables from that enclosing scope and keeps them alive after the outer function returns. Closures are a common application of higher-order functions: the outer function returns the inner function, which still accesses the outer scope's variables. The FuncMage document presents closures as the mechanism for persistent state without global variables, and Exercise 2 (the Memory Depths) is dedicated to them.

## Exercise 2: Memory Depths

File: `ex2/scope_mysteries.py`. Authorized: `nonlocal`.

### Required functions

```python
def mage_counter() -> Callable
def spell_accumulator(initial_power: int) -> Callable
def enchantment_factory(enchantment_type: str) -> Callable
def memory_vault() -> dict[str, Callable]
```

- `mage_counter` — return a counter closure starting at 1 that persists between calls. Two counters created separately must have independent state. State lives in the closure, not a global.
- `spell_accumulator(initial_power)` — each call adds an amount to the running total and returns the new total, starting from `initial_power`.
- `enchantment_factory(enchantment_type)` — return a function that takes an item name and produces `"enchantment_type item_name"`, e.g. `"Flaming Sword"`. Different factories produce different enchantments.
- `memory_vault` — return a dict with `'store'` (key, value) and `'recall'` (key → value or `"Memory not found"`) functions backed by a private closure-held store.

## `nonlocal` vs `global`

The project forbids global variables but explicitly authorizes `nonlocal`. `nonlocal` rebinds a name in the nearest enclosing function scope, so a closure can mutate its captured state without touching module-level globals; `global` would reach outside the function to shared module state, defeating the functional-purity goal.

## Lambdas as closures and late binding

Lambdas are closures in exactly the same way nested `def` functions are: `def outer_func(x): y = 4; return lambda z: x + y + z` captures `x` and `y` from the enclosing scope.

The classic pitfall is **late binding** inside loops. Free variables are looked up when the lambda is *called*, not when it is defined, so all lambdas created in a loop see the final loop value:

```python
funcs = []
for n in ("one", "two", "three"):
    funcs.append(lambda: print(n))
# every f() prints "three"
```

Two fixes bind the value at definition time: the default-argument idiom `lambda n=n: print(n)`, or a factory function that receives the value as a parameter and returns the lambda. Note that a nested `def` referencing the loop variable behaves the same way; the difference is only whether the value enters as an argument or from the enclosing scope.

## Example output

```
Testing mage counter...
counter_a call 1: 1
counter_a call 2: 2
counter_b call 1: 1

Testing spell accumulator...
Base 100, add 20: 120
Base 100, add 30: 150

Testing enchantment factory...
Flaming Sword
Frozen Shield

Testing memory vault...
Store 'secret' = 42
Recall 'secret': 42
Recall 'unknown': Memory not found
```

## Reflection questions from the source

- How do closures enable functions to "remember" their creation environment?
- What are the benefits of lexical scoping in functional programming?
- Why is `global` forbidden but `nonlocal` allowed? What are the key differences?

## See Also

- [Functional Programming in Python](functional-programming-in-python.md)
- [Python Higher-Order Functions](python-higher-order-functions.md)
- [Python Decorators](python-decorators.md)
