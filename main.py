#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza.

Writes one short pitch for a 1 kg high-protein pizza to /output/entry.txt.
Standard library only.
"""

import os

PITCH = (
    "One kilo of pizza, around 150 g of protein, zero compromise. "
    "Start with a two-ingredient crust: 300 g Greek yogurt kneaded with "
    "300 g self-raising flour, five minutes, no yeast, no waiting. "
    "Spread 150 g rich tomato sauce, then 150 g low-fat mozzarella that "
    "melts into golden pools. Top with 200 g seasoned chicken breast, "
    "sliced thin, plus spinach and a drizzle of olive oil. "
    "Bake at 220 C for 18 minutes until the crust blisters and the cheese "
    "bubbles. A whole kilo of pizza that tastes like a treat, not a chore, "
    "from any home oven."
)


def main() -> None:
    text = PITCH.strip()
    assert 1 <= len(text) <= 600, f"pitch length {len(text)} out of range"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
