"""Day 19 helper: colourblind-safe palette and WCAG contrast checker."""

OKABE_ITO = {
    "black": "#000000", "orange": "#E69F00", "sky_blue": "#56B4E9", "bluish_green": "#009E73",
    "yellow": "#F0E442", "blue": "#0072B2", "vermillion": "#D55E00", "reddish_purple": "#CC79A7",
}


def hex_to_rgb(code):
    """Convert '#RRGGBB' to an (r, g, b) tuple of ints."""
    code = code.lstrip("#")
    return tuple(int(code[i:i + 2], 16) for i in (0, 2, 4))


def luminance(rgb):
    """Relative luminance as defined by WCAG 2.x."""
    def channel(c):
        c = c / 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (channel(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(hex_a, hex_b):
    """Contrast ratio between two colours (1 to 21)."""
    la, lb = luminance(hex_to_rgb(hex_a)), luminance(hex_to_rgb(hex_b))
    lighter, darker = max(la, lb), min(la, lb)
    return (lighter + 0.05) / (darker + 0.05)


def grayscale_value(hex_code):
    """Approximate grayscale brightness (0-255) to test print readability."""
    r, g, b = hex_to_rgb(hex_code)
    return round(0.299 * r + 0.587 * g + 0.114 * b)


if __name__ == "__main__":
    print("Contrast of each palette colour against a white background:")
    for name, code in OKABE_ITO.items():
        ratio = contrast_ratio(code, "#FFFFFF")
        status = "ok (>=3 for graphics)" if ratio >= 3 else "low - add markers or outlines"
        print(f"  {name:15s} {code}  ratio {ratio:5.2f}  gray {grayscale_value(code):3d}  {status}")
