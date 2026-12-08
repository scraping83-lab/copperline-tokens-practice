"""Every text-on-background token pairing must meet WCAG AA contrast."""
import json
import sys

MINIMUM = 4.5
TOKENS = json.load(open("tokens.json"))


def luminance(hex_color):
    channels = [int(hex_color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    linear = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def contrast(foreground, background):
    lighter, darker = sorted((luminance(foreground), luminance(background)), reverse=True)
    return (lighter + 0.05) / (darker + 0.05)


def main():
    colors = TOKENS["color"]
    failures = []
    print("| text | background | ratio | minimum |")
    print("|---|---|---|---|")
    for text, background in TOKENS["pairing"]:
        if text not in colors or background not in colors:
            failures.append(f"{text} on {background} references a token that does not exist")
            print(f"| {text} | {background} | - | {MINIMUM} | FAIL |")
            continue
        ratio = contrast(colors[text], colors[background])
        status = "ok" if ratio >= MINIMUM else "FAIL"
        print(f"| {text} | {background} | {ratio:.2f} | {MINIMUM} | {status} |")
        if ratio < MINIMUM:
            failures.append(f"{text} on {background} is {ratio:.2f}:1, below {MINIMUM}:1")

    if failures:
        print("\nContrast failures:")
        for failure in failures:
            print(f"- {failure}")
        sys.exit(1)
    print(f"\nAll {len(TOKENS['pairing'])} pairings meet {MINIMUM}:1")


if __name__ == "__main__":
    main()
