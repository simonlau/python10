# Python Decorators

> Sources: FuncMage Chronicles project document, Unknown; Guvi (Vishalini Devarajan), 2026-07-07; Real Python (Geir Arne Hjelle), 2026-09-01
> Raw: [funcmage-functional-programming.md](../../raw/python/funcmage-functional-programming.md); [2026-07-07-functools-deep-dive-lru-cache-reduce-partial.md](../../raw/python/2026-07-07-functools-deep-dive-lru-cache-reduce-partial.md); [2026-09-01-primer-on-python-decorators.md](../../raw/python/2026-09-01-primer-on-python-decorators.md)
> Updated: 2026-12-16

## Overview

A decorator is a function that takes a function and returns a replacement function, usually a wrapper that runs extra behavior before or after the original. Because the wrapper closes over the decorated function, decorators are a direct application of closures and higher-order functions. Practical uses include logging, enforcing access control, caching, and measuring execution time. The FuncMage document treats them as the final trial of the Function Mage, alongside `@staticmethod`.

## How decorators work

Functions are first-class objects: a bare name (`say_hello`) is a *reference* to the function, while `say_hello()` calls it. That lets functions be passed as arguments and returned from other functions.

```python
def decorator(func):
    def wrapper():
        print("Something is happening before the function is called.")
        func()
        print("Something is happening after the function is called.")
    return wrapper

def say_whee():
    print("Whee!")

say_whee = decorator(say_whee)
```

After the reassignment, `say_whee` points to `wrapper`, which still holds the original function as `func`. The `@decorator` syntax is just shorthand for `say_whee = decorator(say_whee)`.

The same decorator can be reused across functions. A robust decorator forwards arguments and preserves the return value:

```python
import functools

def decorator(func):
    @functools.wraps(func)
    def wrapper_decorator(*args, **kwargs):
        # Do something before
        value = func(*args, **kwargs)
        # Do something after
        return value
    return wrapper_decorator
```

This is the boilerplate template for most decorators. Without `*args`/`**kwargs`, decorating a function that takes arguments raises `TypeError`; without returning `value`, the decorated function returns `None`.

## Common real-world examples

- **Timing** (`@timer`) — measure runtime with `time.perf_counter()` and print it, e.g. `Finished waste_some_time() in 0.0010 secs`. For precise measurement, prefer the `timeit` module.
- **Debugging** (`@debug`) — print the call signature and return value; can be applied manually to already-defined functions (`math.factorial = debug(math.factorial)`) since `@` syntax isn't available there.
- **Slowing down code** (`@slow_down`) — call `time.sleep()` before delegating, useful for rate-limiting.
- **Registering plugins** (`@register`) — a decorator needn't wrap at all: it can store the function in a `PLUGINS` dict and return it unchanged.
- **Authentication** (`@login_required`) — e.g. a Flask route that redirects unauthenticated users; real frameworks provide battle-tested versions like Flask-Login.

## Advanced patterns

- **Decorating classes** — decorate individual methods (`@property`, `@classmethod`, `@staticmethod`) or the whole class (`@dataclass` means `PlayingCard = dataclass(PlayingCard)`). Decorating a class does *not* decorate its methods; `@timer` on a class only times instantiation.
- **Nesting decorators** — stacking applies bottom-up: `@debug` over `@do_twice` is `debug(do_twice(greet))`, so the greeting runs twice but the debug output appears once. Swapping the order changes the output.
- **Decorators with arguments** — add one more layer: `@repeat(num_times=4)` means `repeat(num_times=4)` must return the actual decorator, giving three `return` statements in total.
- **Optional arguments** — the `_func=None, *, key=value` idiom lets a decorator be used both as `@name` and `@name(key=value)`; the `*` forces keyword-only configuration.
- **Tracking state** — store state on the wrapper function (`wrapper.num_calls = 0`) or use a class implementing `.__call__()` (e.g., `CountCalls`, which uses `functools.update_wrapper()` in `.__init__`).
- **Singletons** — a class decorator can store the first instance and return it on later calls (`first_one is another_one` → `True`).
- **Caching** — a cache decorator stores results in a dict keyed by arguments; the stdlib `@functools.lru_cache` and `@functools.cache` are the production versions.

## Preserving metadata with functools.wraps

Without `@wraps`, the wrapper replaces the original and the decorated function loses its identity: `greet.__name__` becomes `'wrapper'` and `greet.__doc__` becomes `None`, which confuses `help()`, debuggers, documentation generators, and test frameworks. Applying `@wraps(func)` copies the original name and docstring back (via `functools.update_wrapper()`). One line prevents a class of subtle bugs.

## `@staticmethod` vs instance methods

A static method is attached to the class namespace but receives neither `self` nor `cls`; it behaves like a plain function reachable through the class, which is why `validate_mage_name` can be called without an instance. An instance method receives `self`, so `cast_spell` can participate in the object's state and decorators that wrap it.

## Exercise 4: Master's Tower

File: `ex4/decorator_mastery.py`. Authorized: `functools.wraps`, `staticmethod`.

### Required functions

```python
def spell_timer(func: Callable) -> Callable
def power_validator(min_power: int) -> Callable
def retry_spell(max_attempts: int) -> Callable

class MageGuild:
    @staticmethod
    def validate_mage_name(name: str) -> bool
    def cast_spell(self, spell_name: str, power: int) -> str
```

- `spell_timer` — print `"Casting function_name..."` before execution and `"Spell completed in X.XXX seconds"` after (3 decimal places); use `functools.wraps` to preserve metadata and return the original result.
- `power_validator(min_power)` — a parameterized decorator factory: if `power >= min_power`, call the function; otherwise return `"Insufficient power for this spell"`.
- `retry_spell(max_attempts)` — on exception, retry up to `max_attempts` times, printing `"Spell failed, retrying... (attempt n/max_attempts)"`; if all attempts fail return `"Spell casting failed after max_attempts attempts"`, otherwise return the successful result.
- `MageGuild.validate_mage_name` — static method; a name is valid if it is at least 3 characters and contains only letters/spaces.
- `MageGuild.cast_spell` — instance method decorated with `power_validator(min_power=10)`; on success returns `"Successfully cast <spell_name> with <power> power"`, otherwise `"Insufficient power for this spell"`.

The document suggests `time.sleep` to simulate casting time.

### Example output

```
Testing spell timer...
Casting fireball...
Spell completed in 0.101 seconds
Result: Fireball cast!

Testing retrying spell...
Spell failed, retrying... (attempt 1/3)
Spell failed, retrying... (attempt 2/3)
Spell casting failed after 3 attempts
Waaaaaaagh spelled!

Testing MageGuild...
True
False
Successfully cast Lightning with 15 power
Insufficient power for this spell
```

## Reflection questions from the sources

- How do decorators enable separation of concerns?
- What's the difference between `@staticmethod` and regular instance methods?
- Does the order of decorators matter in Python?

## See Also

- [Functional Programming in Python](functional-programming-in-python.md)
- [Python Closures and Lexical Scoping](python-closures-and-lexical-scoping.md)
- [Python functools](python-functools.md)
- [Python Higher-Order Functions](python-higher-order-functions.md)
