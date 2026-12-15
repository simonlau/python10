#!/usr/bin/env python3

from operator import itemgetter
from typing import TypedDict


class Artifact(TypedDict):
    name: str
    power: int
    type: str


def artifact_sorter(artifacts: list[Artifact]) -> list[Artifact]:
    return sorted(artifacts, reverse=True, key=itemgetter("power"))


class Mage(TypedDict):
    name: str
    power: int
    element: str


def power_filter(mages: list[Mage], min_power: int) -> list[Mage]:
    return list(filter(lambda mage: mage["power"] >= min_power, mages))


def spell_transformer(spells: list[str]) -> list[str]:
    # ruff: ignore[unnecessary-map]
    return list(map(lambda spell: f"*{spell}*", spells))


class PowerInfo(TypedDict):
    max_power: int
    min_power: int
    avg_power: float


def mage_stats(mages: list[Mage]) -> PowerInfo:
    return PowerInfo(
        max_power=max(m["power"] for m in mages),
        min_power=min(m["power"] for m in mages),
        avg_power=round(sum(m["power"] for m in mages) / len(mages), 2),
    )


def main() -> None:
    artifacts: list[Artifact] = [
        {"name": "Earth Shield", "power": 108, "type": "focus"},
        {"name": "Wind Cloak", "power": 71, "type": "accessory"},
        {"name": "Fire Staff", "power": 106, "type": "relic"},
        {"name": "Wind Cloak", "power": 101, "type": "armor"},
    ]
    mages: list[Mage] = [
        {"name": "Sage", "power": 93, "element": "earth"},
        {"name": "Alex", "power": 96, "element": "shadow"},
        {"name": "River", "power": 53, "element": "light"},
        {"name": "Jordan", "power": 97, "element": "fire"},
        {"name": "Zara", "power": 62, "element": "water"},
        {"name": "Nova", "power": 59, "element": "wind"},
        {"name": "Kai", "power": 71, "element": "ice"},
    ]
    spells = ["tsunami", "blizzard", "lightning", "flash"]
    print("\n======artifact_sorter======")
    print(artifact_sorter(artifacts))
    print("\n========power_filter========")
    print(power_filter(mages, 70))
    print("\n=====spell_transformer=====")
    print(spell_transformer(spells))
    print("\n========mage_stats========")
    print(mage_stats(mages))


if __name__ == "__main__":
    main()
