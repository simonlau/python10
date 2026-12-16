# Python Decorators

> Sources: FuncMage Chronicles project document, Unknown; Guvi (Vishalini Devarajan), 2026-07-07
> Raw: [funcmage-functional-programming.md](../../raw/python/funcmage-functional-programming.md); [2026-07-07-functools-deep-dive-lru-cache-reduce-partial.md](../../raw/python/2026-07-07-functools-deep-dive-lru-cache-reduce-partial.md)
> Updated: 2026-12-16

## Overview

A decorator is a function that takes a function and returns a replacement function, usually a wrapper that runs extra behavior before or after the original. Because the wrapper closes over the decorated function, decorators are a direct application of closures and higher-order functions. The FuncMage document treats them as the final trial of the Function Mage, alongside `@staticmethod`.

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

## Preserving metadata with functools.wraps

Without `@wraps`, the wrapper replaces the original and the decorated function loses its identity: `greet.__name__` becomes `'wrapper'` and `greet.__doc__` becomes `None`. Applying `@wraps(func)` to the wrapper copies the original name and docstring back, keeping `help()`, debuggers, documentation generators, and test frameworks working. One line prevents a class of subtle bugs.

## `@staticmethod` vs instance methods

A static method is attached to the class namespace but receives neither `self` nor `cls`; it behaves like a plain function reachable through the class, which is why `validate_mage_name` can be called without an instance. An instance method receives `self`, so `cast_spell` can participate in the object's state and decorators that wrap it.

## Reflection questions from the source

- How do decorators enable separation of concerns?
- What's the difference between `@staticmethod` and regular instance methods?

## See Also

- [Functional Programming in Python](functional-programming-in-python.md)
- [Python Closures and Lexical Scoping](python-closures-and-lexical-scoping.md)
- [Python functools](python-functools.md)
