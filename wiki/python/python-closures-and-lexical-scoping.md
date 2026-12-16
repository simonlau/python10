# Python Closures and Lexical Scoping

> Sources: FuncMage Chronicles project document, Unknown; Real Python (Andre Burgaud), 2026-12-11; GeeksforGeeks, 2026-07-01; Real Python (Leodanis Pozo Ramos), 2024-10-30
> Raw: [funcmage-functional-programming.md](../../raw/python/funcmage-functional-programming.md); [2026-12-11-how-to-use-python-lambda-functions.md](../../raw/python/2026-12-11-how-to-use-python-lambda-functions.md); [2026-07-01-higher-order-functions-in-python.md](../../raw/python/2026-07-01-higher-order-functions-in-python.md); [2024-10-30-python-closures-common-use-cases-and-examples.md](../../raw/python/2024-10-30-python-closures-common-use-cases-and-examples.md)
> Updated: 2026-12-16

## Overview

Lexical scoping means a function resolves names from the environment where it was *defined*, not where it is called. A closure is a function that retains access to its lexical scope even when executed outside that scope: the inner function captures objects from the enclosing function's scope and keeps them alive after the outer function returns. Closures are a common application of higher-order functions. The FuncMage document presents them as the mechanism for persistent state without global variables, and Exercise 2 (the Memory Depths) is dedicated to them.

## Anatomy of a closure

In Python, a closure is a function that you *define in* and *return from* another function. Three components are required:

1. **An outer/enclosing function** that contains the inner function and defines variables it can access.
2. **Variables local to the outer function**, retained by Python for the closure even after the outer function returns.
3. **An inner/nested function** that accesses (and possibly updates) those variables.

"All closures are inner functions, but not all inner functions are closures." An inner function becomes a closure only when the outer function returns it as a function object:

```python
def outer_func():
    name = "Pythonista"
    def inner_func():
        print(f"Hello, {name}!")
    return inner_func

greeter = outer_func()
greeter()  # Hello, Pythonista!
```

A `lambda` can build a closure too: `return lambda: print(f"Hello, {name}!")`.

**Captured variables** are attached to the closure when the outer function is called, even ones defined *after* the inner function but before the return, and even though the containing scope is gone. That's why a closure is "a function with an extended scope":

```python
def outer_func(outer_arg):
    local_var = "Outer local variable"
    def closure():
        print(outer_arg, local_var, another_local_var)
    another_local_var = "Another outer local variable"
    return closure
```

## Updating captured variables

- **Immutable object** (e.g., an `int` counter): use `nonlocal` so the inner function can rebind the enclosing name:

```python
def make_counter():
    count = 0
    def counter():
        nonlocal count
        count += 1
        return count
    return counter   # calls return 1, 2, 3
```

- **Mutable object** (e.g., a `list`): modify it in place; `nonlocal` isn't needed:

```python
def make_appender():
    items = []
    def appender(new_item):
        items.append(new_item)
        return items
    return appender
```

## Common use cases

- **Factory functions** — build similar functions with different configuration. `make_root_calculator(root_degree, precision=2)` returns closures: `square_root(42)` gives `6.4807` (degree 2, precision 4) and `cubic_root(42)` gives `3.48`.
- **Stateful functions** — retain state between calls. `cumulative_average()` keeps a `data` list; successive calls with 12, 13, 11, 10 return `12.0`, `12.5`, `12.0`, `11.5`.
- **Callback functions** — carry context into event handlers, e.g. a Tkinter button's `command=callback("Hello, World!")`, where `command` accepts no-argument callables.
- **Decorators** — function-based decorators *are* closures: an outer function takes a function and returns a wrapper closure that adds behavior before/after it.
- **Memoization** — cache results in a closure-held dict. A `memoize` decorator around a `sleep(0.5)` operation cut a six-call run from about `3.02610950000053` seconds to `1.5151869590008573`. The standard library offers `@cache` and `@lru_cache` from `functools` instead.
- **Encapsulation** — hide data in a private scope. A function-based `Stack()` closure exposes only `push`/`pop`, unlike a class whose `._items` is reachable by dot notation. (The data is still inspectable via `stack.push.__closure__[0].cell_contents`.)

## Alternatives: callable instances

A closure can be replaced by a class implementing `.__call__()`, producing callable instances that are easier to reason about. `RootCalculator(root_degree, precision)` behaves like `make_root_calculator()` but exposes configuration as attributes (`cubic_root.root_degree` → `3`).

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

## Reflection questions from the sources

- How do closures enable functions to "remember" their creation environment?
- What are the benefits of lexical scoping in functional programming?
- Why is `global` forbidden but `nonlocal` allowed? What are the key differences?

## See Also

- [Functional Programming in Python](functional-programming-in-python.md)
- [Python Higher-Order Functions](python-higher-order-functions.md)
- [Python Decorators](python-decorators.md)
- [Python Lambda Expressions](python-lambda-expressions.md)
- [Python functools](python-functools.md)
