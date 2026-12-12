"""Measure WCAG contrast using the site's actual colour tokens."""

from pathlib import Path
import re

site = Path(__file__).resolve().parents[1]
palette = "Warm Obsidian, Alabaster, Stone & Brushed Brass"
css = (site / "site.css").read_text()
root = re.search(r":root\s*\{([^}]+)", css)[1]
colors = dict(re.findall(r"--([\w-]+):\s*(#[\da-fA-F]{6})\s*;", root))
names = {"ink": "charcoal", "soft": "soft ink", "deep": "deep brass",
         "mat": "pale brass", "brass": "brushed brass"}
minimum = 4.5


def luminance(hex_value):
    rgb = [int(hex_value[i : i + 2], 16) / 255 for i in (1, 3, 5)]
    linear = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in rgb]
    return sum(v * w for v, w in zip(linear, (0.2126, 0.7152, 0.0722)))


def contrast(fg, bg):
    low, high = sorted(map(luminance, (colors[fg], colors[bg])))
    return (high + 0.05) / (low + 0.05)


pairs = [(fg, bg) for fg in ("ink", "soft", "obsidian", "deep")
         for bg in ("alabaster", "stone", "mat")]
pairs += [(fg, bg) for fg in ("alabaster", "brass")
          for bg in ("obsidian", "ink")]
ratios = {(fg, bg): contrast(fg, bg) for fg, bg in pairs}
fg_min, bg_min = min(ratios, key=ratios.get)
summary = (f"The lowest specified text contrast is {ratios[fg_min, bg_min]:.2f}:1 "
           f"for {names.get(fg_min, fg_min)} on {names.get(bg_min, bg_min)}.")


if __name__ == "__main__":
    for token, value in colors.items():
        r, g, b = bytes.fromhex(value[1:])
        assert r >= g >= b, (token, value)
    overlays = re.findall(r"--([\w-]+):\s*rgb\((\d+ \d+ \d+) / ([.\d]+)\)", root)
    assert {name: float(alpha) for name, _, alpha in overlays} == {"shade": .92, "fade": .81}
    for name, rgb, _ in overlays:
        assert bytes(map(int, rgb.split())) == bytes.fromhex(colors["obsidian"][1:]), name

    rows = [
        f"# {palette}",
        "",
        "| Foreground | Background | Ratio | Required | Pass |",
        "|---|---|---:|---:|---|",
    ]
    for (fg, bg), ratio in ratios.items():
        rows.append(f"| {names.get(fg, fg)} {colors[fg]} | {names.get(bg, bg)} {colors[bg]} "
                    f"| {ratio:.2f}:1 | {minimum}:1 | {'Yes' if ratio >= minimum else 'No'} |")
    rows += ["", summary]
    (site / "contrast.md").write_text("\n".join(rows) + "\n")
    print("\n".join(rows))
    assert min(ratios.values()) >= minimum, summary
