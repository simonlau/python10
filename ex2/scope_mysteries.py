#!/usr/bin/env python3


from collections.abc import Callable
from typing import TypedDict


def mage_counter() -> Callable[[], int]:
    count = 0

    def counter() -> int:
        nonlocal count
        count += 1
        return count

    return counter


def spell_accumulator(initial_power: int) -> Callable[[int], int]:
    total = initial_power

    def acc(power: int) -> int:
        nonlocal total
        total += power
        return total

    return acc


def enchantment_factory(enchantment_type: str) -> Callable[[str], str]:
    def inner(item_name: str) -> str:
        return f"{enchantment_type} {item_name}"

    return inner


class Vault(TypedDict):
    store: Callable[[str, int], None]
    recall: Callable[[str], str | int]


def memory_vault() -> Vault:
    memory: dict[str, int] = {}

    def store(key: str, value: int) -> None:
        memory[key] = value

    def recall(key: str) -> str | int:
        if key not in memory:
            return "Memory not found"
        return memory[key]

    return {"store": store, "recall": recall}


def main() -> None:
    c_a, c_b = mage_counter(), mage_counter()
    print(
        "\nTesting mage counter...",
        f"counter_a call 1: {c_a()}",
        f"counter_a call 2: {c_a()}",
        f"counter_b call 1: {c_b()}",
        sep="\n",
    )

    initial_power = 100
    spell_acc = spell_accumulator(initial_power)
    print(
        "\nTesting spell accumulator...",
        f"Base: {initial_power}, add 20: {spell_acc(20)}",
        f"Base: {initial_power}, add 30: {spell_acc(30)}",
        sep="\n",
    )

    ench_1 = enchantment_factory("Flaming")
    ench_2 = enchantment_factory("Frozen")
    print(
        "\nTesting enchantment factory...",
        f"{ench_1('Sword')}",
        f"{ench_2('Shield')}",
        sep="\n",
    )

    vault = memory_vault()
    key, value = "secret", 42
    vault["store"](key, value)
    print(
        f"\nTesting memory vault...\nStore '{key}' = {value}",
        f"Recall '{key}': {vault['recall'](key)}",
        sep="\n",
    )
    try:
        print(f"Recall 'unknown': {vault['recall']('unknown')}")
    except KeyError:
        print("Recall 'unknown': Memory not found")


if __name__ == "__main__":
    main()
