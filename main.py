"""Render a kitchen-only vanilla-coffee room scent recipe."""
import os
from pathlib import Path

RECIPE = {
    "title": "Luxury Vanilla-Coffee Room Scent (simmer pot, room use only)",
    "items": [
        "500ml water",
        "2 tbsp (about 12g) whole coffee beans, lightly cracked",
        "1 tsp vanilla extract, or 1/2 vanilla pod, split",
        "1 cinnamon stick",
        "2 wide strips orange peel (no white pith)",
        "1 tsp brown sugar (optional, for caramel depth)",
    ],
    "method": [
        "Add everything to a small saucepan.",
        "Bring just to a boil, then reduce to the lowest simmer.",
        "Simmer uncovered 20-30 min, topping up with hot water as needed; never leave unattended.",
        "Turn off heat and let the steam drift through the room. Strain and discard after use.",
    ],
    "scent": "Scent: warm roasted coffee first, then soft vanilla and cinnamon, with a bright orange lift — like a quiet cafe at dusk.",
    "note": "Note: fragrance only; do not apply to skin or drink.",
}


def compose(recipe: dict) -> str:
    lines = [recipe["title"], "", "You need:"]
    lines += [f"- {item}" for item in recipe["items"]]
    lines += ["", "Method:"]
    lines += [f"{i}. {step}" for i, step in enumerate(recipe["method"], 1)]
    lines += ["", recipe["scent"], recipe["note"], ""]
    text = "\n".join(lines)
    # Safety + size guard: room fragrance only, within the 1000-char cap.
    assert "do not apply to skin" in text
    if len(text) > 1000:
        raise ValueError(f"scent recipe too long: {len(text)} chars")
    return text


def write_entry(text: str) -> None:
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
    except OSError:
        env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
        out = Path(env_dir, "entry.txt") if env_dir else Path("./entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    write_entry(compose(RECIPE))
