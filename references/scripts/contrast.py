"""Measure WCAG contrast for two opaque sRGB colors."""
import argparse
import re


def hex_color(value):
    if not re.fullmatch(r"#?[0-9a-fA-F]{6}", value):
        raise argparse.ArgumentTypeError("use a six-digit sRGB color, e.g. '#162121'")
    return "#" + value.lstrip("#").upper()


def luminance(color):
    channels = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    linear = [
        channel / 12.92 if channel <= 0.04045 else ((channel + 0.055) / 1.055) ** 2.4
        for channel in channels
    ]
    return sum(weight * channel for weight, channel in zip((0.2126, 0.7152, 0.0722), linear))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("foreground", type=hex_color)
    parser.add_argument("background", type=hex_color)
    args = parser.parse_args()
    lighter, darker = sorted(
        (luminance(args.foreground), luminance(args.background)), reverse=True
    )
    ratio = (lighter + 0.05) / (darker + 0.05)
    print(f"{args.foreground} on {args.background}: {ratio:.4f}:1")
    print(f"WCAG 2.2 AA normal text (4.5:1): {'pass' if ratio >= 4.5 else 'fail'}")
    print(f"WCAG 2.2 AA large text / applicable non-text (3:1): {'pass' if ratio >= 3 else 'fail'}")


if __name__ == "__main__":
    main()
