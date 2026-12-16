#!/usr/bin/env python3


from collections.abc import Callable, Sequence
from typing import TypeAlias

Spell: TypeAlias = Callable[[str, int], str]
Predicate: TypeAlias = Callable[[str, int], bool]


def heal(target: str, power: int) -> str:
    return f"Heal restores {target} for {power} HP"


def fireball(target: str, power: int) -> str:
    return f"Fireball hits {target} for {power} damage"


def lightning(target: str, power: int) -> str:
    return f"Lightning strikes {target} for {power} damage"


MIN_POWER = 15


def is_strong(target: str, power: int) -> bool:
    return power >= MIN_POWER and target.casefold() != "elf"


def spell_combiner(
    spell1: Spell, spell2: Spell
) -> Callable[[str, int], tuple[str, str]]:
    def result(target: str, power: int) -> tuple[str, str]:
        return spell1(target, power), spell2(target, power)

    return result


def power_amplifier(base_spell: Spell, multiplier: int) -> Spell:
    def result(target: str, power: int) -> str:
        return base_spell(target, power * multiplier)

    return result


def conditional_caster(condition: Predicate, spell: Spell) -> Spell:
    def result(target: str, power: int) -> str:
        if not condition(target, power):
            return "Spell fizzled"
        return spell(target, power)

    return result


def spell_sequence(spells: Sequence[Spell]) -> Callable[[str, int], list[str]]:
    frozen = tuple(spells)

    def result(target: str, power: int) -> list[str]:
        return [spell(target, power) for spell in frozen]

    return result


def main() -> None:
    # Example for spell_combiner
    combined = spell_combiner(fireball, heal)
    res_combined = combined("Dragon", 10)
    print(
        "\nTesting spell combiner...\n"
        "Combined spell result: "
        f"{res_combined[0]}, {res_combined[1]}\n"
    )

    # Example for power_amplifier
    power_amp = power_amplifier(lightning, 3)
    res_amp = power_amp("Goblin", 10)
    print(f"Testing power amplifier...\nPower amplifier result: {res_amp}\n")

    # Example for conditional_caster
    spell_cond = conditional_caster(is_strong, fireball)
    res_cond1 = spell_cond("Wizard", 10)
    res_cond2 = spell_cond("Goblin", 20)
    print(
        "Testing conditional caster...\n"
        "Conditional caster result:\n"
        "  -> Example 1 (False Condition):\n"
        f"    {res_cond1}\n"
        "  -> Example 2 (True Condition):\n"
        f"    {res_cond2}\n"
    )

    # Example for spell_sequence
    spell_seq = spell_sequence([fireball, heal, lightning])
    res_seq = spell_seq("Knight", 12)
    print(
        f"Testing spell sequence...\nSpell sequence result (list): {res_seq}\n"
    )


if __name__ == "__main__":
    main()
