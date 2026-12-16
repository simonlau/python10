# Functional Programming in Python

> Sources: FuncMage Chronicles project document, Unknown
> Raw: [funcmage-functional-programming.md](../../raw/python/funcmage-functional-programming.md)
> Updated: 2026-12-16

## Overview

Functional programming in Python treats functions as first-class values that can be passed around, stored in variables, and transformed like any other data. The FuncMage project document (version 3.2) frames this paradigm as five "realms": lambda expressions, higher-order functions, lexical scoping and closures, the `functools` module, and decorators with class methods. The philosophy it stresses is understanding *why* functional patterns are powerful, not just *how* to implement them.

## Core ideas

- **First-class functions** — functions can be passed as arguments, returned from other functions, and stored in data structures.
- **Purity where practical** — the project forbids global variables, asking students to "embrace functional purity when possible" and maintain state through closures instead.
- **Composition** — small functions combine into larger behavior through higher-order functions and decorators.
- **In-memory data transformation** — file I/O is forbidden; exercises focus on transforming lists, dicts, and strings.

## The five realms (exercises)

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
