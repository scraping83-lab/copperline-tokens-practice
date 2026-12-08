"""Build the style guide site from the design tokens."""
import json
from pathlib import Path
from string import Template

TOKENS = json.load(open("tokens.json"))
COLORS = TOKENS["color"]
SITE = Path("site")
PAGE = Template(Path("templates/styleguide.html").read_text())


def swatches():
    return "\n".join(
        f'<div class="swatch" style="background:{code}"><span>{name}<br>{code}</span></div>'
        for name, code in COLORS.items())


def pairings():
    return "\n".join(
        f'<div class="pair" style="background:{COLORS[bg]};color:{COLORS[fg]}">{fg} on {bg}: Payment sent</div>'
        for fg, bg in TOKENS["pairing"])


def type_scale():
    gap = TOKENS["space"]["sm"]
    return "\n".join(
        f'<p style="font-size:{size}px;margin:0 0 {gap}px">{name} {size}px &middot; The quick brown fox</p>'
        for name, size in TOKENS["type"]["scale"].items())


def spacing():
    return "\n".join(
        f'<div class="row"><span>{name} {size}px</span><div class="bar" style="width:{size * 4}px"></div></div>'
        for name, size in TOKENS["space"].items())


def main():
    body = ("<h1>Copperline UI</h1>"
            '<p class="lead">Design tokens for Copperline Payments, rendered from tokens.json.</p>'
            f'<h2>Color</h2><div class="grid">{swatches()}</div>'
            f"<h2>Text on background</h2>{pairings()}"
            f"<h2>Type scale</h2>{type_scale()}"
            f"<h2>Spacing</h2>{spacing()}")
    SITE.mkdir(exist_ok=True)
    (SITE / "index.html").write_text(PAGE.substitute(body=body, font=TOKENS["type"]["font"]))
    page = (SITE / "index.html").read_text()
    missing = [name for name in COLORS if name not in page]
    if missing:
        raise SystemExit(f"Style guide is missing tokens: {', '.join(missing)}")
    print(f"Built the style guide: {len(COLORS)} colors, {len(TOKENS['pairing'])} pairings")


if __name__ == "__main__":
    main()
