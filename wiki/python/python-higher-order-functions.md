# Python Higher-Order Functions

> Sources: FuncMage Chronicles project document, Unknown
> Raw: [funcmage-functional-programming.md](../../raw/python/funcmage-functional-programming.md)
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

## Reflection questions from the source

- How do higher-order functions enable code reuse and composition?
- What makes functions "first-class citizens" in Python?
- From which package is it recommended to use `Callable`? (`collections.abc` per the project's import rules.)
- What is the purpose of `callable()`?

## See Also

- [Functional Programming in Python](functional-programming-in-python.md)
- [Python Lambda Expressions](python-lambda-expressions.md)
- [Python Decorators](python-decorators.md)
