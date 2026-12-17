#!/usr/bin/env python3

import functools
import inspect
import time
from collections.abc import Callable
from typing import ParamSpec, TypeVar

P = ParamSpec("P")
R = TypeVar("R")


def spell_timer(func: Callable[P, R]) -> Callable[P, R]:
    @functools.wraps(func)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        print(f"Casting {getattr(func, '__name__', repr(func))}")
        start = time.perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            elapsed = time.perf_counter() - start
            print(f"Spell completed in {elapsed:.3f}")

    return wrapper


def power_validator(
    min_power: int,
) -> Callable[[Callable[P, R]], Callable[P, R | str]]:
    def decorator(func: Callable[P, R]) -> Callable[P, R | str]:
        sig = inspect.signature(func)
        if "power" not in sig.parameters:
            msg = "@power_validator requires 'power' param"
            raise TypeError(msg)

        @functools.wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R | str:
            bound = sig.bind(*args, **kwargs)
            bound.apply_defaults()
            power = bound.arguments["power"]
            if (
                isinstance(power, int)
                and not isinstance(power, bool)
                and power >= min_power
            ):
                return func(*args, **kwargs)
            return "Insufficient power for this spell"

        return wrapper

    return decorator


def retry_spell(
    max_attempts: int,
) -> Callable[[Callable[P, R]], Callable[P, R | str]]:
    def decorator(func: Callable[P, R]) -> Callable[P, R | str]:
        @functools.wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R | str:
            for _ in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                # ruff: ignore[catch-exception-or-base-exception]
                # ruff: ignore[try-except-continue]
                # ruff: ignore[try-except-in-loop]
                except Exception:
                    continue
            return f"Spell casting failed after {max_attempts} attempts"

        return wrapper

    return decorator


MIN_NAME_LEN = 3


class MageGuild:
    @staticmethod
    def validate_mage_name(name: str) -> bool:
        return len(name) >= MIN_NAME_LEN and name.replace(" ", "").isalpha()

    @power_validator(min_power=10)
    # ruff: ignore[unused-self]
    def cast_spell(self, spell_name: str, power: int) -> str:
        return f"Successfully cast {spell_name} with {power} power"


def main() -> None:
    # Master's Tower Test Data
    spells = [
        ("fireball", 30),
        ("flash", 19),
        ("earthquake", 3),
        ("freeze", 22),
    ]

    def fireball() -> str:
        time.sleep(0.1)
        return "Fireball Cast!"

    # Example for spell_timer
    print("Testing spell timer...")
    spell_t = spell_timer(fireball)
    print(f"Result: {spell_t()}\n")

    @power_validator(20)
    def cast_spell(power: int, target: str) -> str:
        return f"Spell hits {target} with {power} power"

    # Example for power_validator
    print("Testing power validator...")
    for spell, power in spells:
        print(f"{cast_spell(power, spell)}")

    # Example for retry_spell
    print("\nTesting retrying spell...")

    flaky_failures = 2

    @retry_spell(max_attempts=3)
    def unstable_spell() -> str:
        nonlocal flaky_failures
        if flaky_failures:
            flaky_failures -= 1
            msg = "Spell failed!"
            raise ValueError(msg)
        return "Oops spelled !"

    @retry_spell(max_attempts=10)
    def stable_spell() -> str:
        return "Oops spelled !"

    # Example for retry_spell
    print(f"{unstable_spell()}\n{stable_spell()}\n")


if __name__ == "__main__":
    main()
