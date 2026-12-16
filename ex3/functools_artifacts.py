#!/usr/bin/env python3

import functools
from collections.abc import Callable
from typing import Any, Literal, TypeAlias

Operation: TypeAlias = Literal["add", "multiply", "max", "min"]


def _reduce_seed(spells: list[int], operation: Operation) -> int:
    match operation:
        case "add":
            return 0
        case "multiply":
            return 1
        case _:
            if not spells:
                raise ValueError
            return spells[0]


def spell_reducer(spells: list[int], operation: Operation) -> int:
    def inner(a: int, b: int) -> int:
        match operation:
            case "add":
                return a + b
            case "multiply":
                return a * b
            case "max":
                return max(a, b)
            case "min":
                return min(a, b)
        raise ValueError

    return functools.reduce(inner, spells, _reduce_seed(spells, operation))


Element: TypeAlias = Literal["air", "water", "earth"]
Enchantment: TypeAlias = Callable[[int, str, str], str]


def partial_enchanter(
    base_enchantment: Enchantment,
) -> dict[Element, Callable[[str], str]]:
    power = 50
    return {
        "air": functools.partial(base_enchantment, power, "air"),
        "water": functools.partial(base_enchantment, power, "water"),
        "earth": functools.partial(base_enchantment, power, "earth"),
    }


@functools.lru_cache
def memoized_fibonacci(n: int) -> int:
    if n < 0:
        raise ValueError
    if n <= 1:
        return n
    return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


def spell_dispatcher() -> Callable[[Any], str]:
    @functools.singledispatch
    def dispatch(spell: Any) -> str:  # ruff: ignore[any-type]
        return f"Unknown spell type: {spell}"

    @dispatch.register
    def _(spell: int) -> str:
        return f"Damage spell: {spell} damage"

    @dispatch.register
    def _(spell: str) -> str:
        return f"Enchantment: {spell}"

    @dispatch.register(list)
    def _(spells: list[object]) -> str:
        return f"Multi-cast: {len(spells)} spells"

    return dispatch


def main() -> None:
    # Ancient Library Test Data
    spell_powers = [27, 19, 22, 35, 31, 41]
    operations: list[Operation] = ["add", "multiply", "max", "min"]

    # Spell Reducer
    print(
        "\nTesting spell reducer...\n"
        f"Sum: {spell_reducer(spell_powers, operations[0])}\n"
        f"Product: {spell_reducer(spell_powers, operations[1])}\n"
        f"Max: {spell_reducer(spell_powers, operations[2])}\n"
    )

    # Partial Enchanter
    def base_enchantment(power: int, element: str, target: str) -> str:
        return f"{element} enchantment hits {target} with {power} power"

    enchantment = partial_enchanter(base_enchantment)
    print(f"Testing partial enchanter...\n{enchantment['water']('Sword')}\n")

    # Memoized Fibonacci
    print(
        "Testing memoized fibonacci...\n"
        f"Fib(0): {memoized_fibonacci(0)}\n"
        f"Fib(1): {memoized_fibonacci(1)}\n"
        f"Fib(10): {memoized_fibonacci(10)}\n"
        f"Fib(15): {memoized_fibonacci(15)}\n"
    )
    print(f"Cache info: {memoized_fibonacci.cache_info()}")

    # Spell Dispatcher
    dispatcher = spell_dispatcher()
    print(
        "Testing spell dispatcher...\n"
        f"\n"
        f"{dispatcher(42)}\n"
        f"{dispatcher('fireball')}\n"
        f"{dispatcher(spell_powers)}\n"
        f"{dispatcher(1.3)}\n"
    )


if __name__ == "__main__":
    main()
