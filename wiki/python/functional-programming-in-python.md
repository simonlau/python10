# Functional Programming in Python

> Sources: FuncMage Chronicles project document, Unknown; Real Python (John Sturtz), 2026-10-11
> Raw: [funcmage-functional-programming.md](../../raw/python/funcmage-functional-programming.md); [2026-10-11-functional-programming-in-python-when-and-how-to-use-it.md](../../raw/python/2026-10-11-functional-programming-in-python-when-and-how-to-use-it.md)
> Updated: 2026-12-16

## Overview

Functional programming is a paradigm in which the primary method of computation is the evaluation of pure functions. A **pure function**'s output follows solely from its input values, with no observable side effects; a functional program proceeds by nested or composed function calls without changing state or mutable data. Python isn't primarily a functional language, but it supports the style well enough to use it where it helps.

## Why use it

- **High level** — you describe the result you want rather than the steps to get there.
- **Transparent** — a pure function's behavior is fully described by its inputs and outputs, which eliminates side effects and eases debugging.
- **Parallelizable** — routines without side effects can more easily run in parallel.

## How Python supports it

Everything in Python is an object, and functions are no exception: they are **first-class citizens**, with the same stature as strings and numbers.

- You can assign a function to a variable and call it through either name.
- You can print a function, store it in a list, and even use it as a dictionary key.
- You can pass a function to another function as an argument (it's then called a **callback**), and return a function from another function.

A function that takes another function as an argument or returns one is a **higher-order function**. Python exposes many built-ins and library helpers this way: `map()`, `filter()`, `functools.reduce()`, and key functions like `sort()`, `sorted()`, `min()`, and `max()`. Decorators are the syntactic shortcut for wrapping one function inside another.

## Core functional tools

- `lambda` — anonymous single-expression functions.
- `map(<f>, <iterable>)` — applies `<f>` to every element and returns an iterator; with several iterables it applies `<f>` in parallel, consuming them in lockstep.
- `filter(<f>, <iterable>)` — keeps the elements for which `<f>` is truthy.
- `functools.reduce(<f>, <iterable>[, <initializer>])` — combines elements two at a time into a single result; an initializer seeds the accumulator.

List comprehensions and generator expressions often replace these constructs with more Pythonic code.

## The five realms (exercises)

The FuncMage project document (version 3.2) frames the paradigm as five realms:

| Exercise | Realm | File | Focus |
|----------|-------|------|-------|
| 0 | Lambda Sanctum | `ex0/lambda_spells.py` | Anonymous functions and lambda expressions |
| 1 | Higher Realm | `ex1/higher_magic.py` | Higher-order functions |
| 2 | Memory Depths | `ex2/scope_mysteries.py` | Lexical scoping and closures |
| 3 | Ancient Library | `ex3/functools_artifacts.py` | The `functools` module |
| 4 | Master's Tower | `ex4/decorator_mastery.py` | Decorators and class methods |

Prerequisites assumed by the document: solid mastery of Python functions, classes, exception handling, and basic data structures.

## Project rules

**Python requirements:** Python 3.10 or later, flake8 coding standard, type hints on all function signatures and return types, exception handling that protects data streams, one file per exercise.

**Authorized imports:** `typing` for advanced hints (`Callable` should come from `collections.abc`), `itertools`, and per-exercise allowances for `functools` and `operator`. All standard classes/collections and built-ins are allowed except `eval()` and `exec()`.

**Forbidden:** external libraries (no pip install), file I/O, complex algorithms, `eval()`/`exec()`, and global variables.

**Output:** terminal examples show the suggested format; the core structure must be kept, but messages may be customized.

**Submission:** work is submitted through the Git repository and evaluated in peer-review, where students may be asked to explain concepts, demonstrate closures, or show how decorators transform functions.

## See Also

- [Python Lambda Expressions](python-lambda-expressions.md)
- [Python Higher-Order Functions](python-higher-order-functions.md)
- [Python Closures and Lexical Scoping](python-closures-and-lexical-scoping.md)
- [Python functools](python-functools.md)
- [Python Decorators](python-decorators.md)
