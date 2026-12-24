#!/usr/bin/env python3
"""Check design tokens written as CSS variables.

  python check_tokens.py tokens.css pairs.json [--scan src]
         [--light ":root"] [--dark '[data-theme="dark"]']

Checks contrast for each listed pair in light and dark, reports variables that
do not resolve, and (with --scan) flags raw colors outside the token file.
Exits with 1 if anything fails. Needs only the Python standard library.
"""
import argparse
import json
import re
import sys
from pathlib import Path

VAR = re.compile(r"var\(\s*(--[\w-]+)\s*(?:,\s*([^()]*(?:\([^()]*\))?[^()]*))?\)")
RAW = re.compile(r"(?<![\w&/-])(?<!href=[\"'])(?<!url\()#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3,4})\b(?!-)"
                 r"|\b(?:rgba?|hsla?|oklch|oklab)\(")
EXTENSIONS = {".css", ".scss", ".js", ".jsx", ".ts", ".tsx", ".vue", ".svelte", ".html"}
SKIP = {"node_modules", ".git", ".next", "dist", "build", "out", "coverage"}


def strip_comments(text):
    """Blank out block comments but keep line numbers."""
    return re.sub(r"/\*.*?\*/", lambda m: re.sub(r"[^\n]", " ", m.group()), text, flags=re.S)


def norm(selector):
    return re.sub(r"\s+", "", selector).replace("'", '"')


def read_block(css, selector):
    """Collect variables from top-level rules whose selector list has `selector`."""
    found, depth, start, head = {}, 0, 0, ""
    for i, ch in enumerate(css):
        if ch == "{":
            if depth == 0:
                head = css[start:i].split(";")[-1]
                start = i + 1
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                if norm(selector) in [norm(s) for s in head.split(",")]:
                    for name, value in re.findall(r"(--[\w-]+)\s*:\s*([^;{}]+)", css[start:i]):
                        found[name] = value.strip()
                start = i + 1
    return found


def resolve(value, tokens, seen=()):
    """Follow var() references. Raises KeyError for a missing or circular one."""
    match = VAR.search(value)
    while match:
        name, fallback = match.group(1), match.group(2)
        if name in seen:
            raise KeyError(f"{name} refers to itself")
        if name in tokens:
            new = resolve(tokens[name], tokens, seen + (name,))
        elif fallback is not None:
            new = resolve(fallback.strip(), tokens, seen)
        else:
            raise KeyError(f"{name} is not defined")
        value = value[:match.start()] + new + value[match.end():]
        match = VAR.search(value)
    return value.strip()


def parse_color(text):
    """Return (r, g, b, a) with channels 0-255, or None if unreadable."""
    text = text.strip().lower()
    if re.fullmatch(r"#(?:[0-9a-f]{3,4}|[0-9a-f]{6}|[0-9a-f]{8})", text):
        h = text[1:]
        if len(h) <= 4:
            h = "".join(c * 2 for c in h)
        alpha = int(h[6:8], 16) / 255 if len(h) == 8 else 1.0
        return (*[int(h[i:i + 2], 16) for i in (0, 2, 4)], alpha)
    match = re.fullmatch(r"rgba?\(([^()]*)\)", text)
    if not match:
        return None
    parts = [p for p in re.split(r"[\s,/]+", match.group(1).strip()) if p]
    if len(parts) not in (3, 4):
        return None
    try:
        rgb = [float(p[:-1]) * 2.55 if p.endswith("%") else float(p) for p in parts[:3]]
        alpha = 1.0
        if len(parts) == 4:
            alpha = float(parts[3][:-1]) / 100 if parts[3].endswith("%") else float(parts[3])
    except ValueError:
        return None
    return (*[min(255, max(0, c)) for c in rgb], min(1, max(0, alpha)))


def luminance(rgb):
    out = []
    for c in rgb:
        c /= 255
        out.append(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4)
    return 0.2126 * out[0] + 0.7152 * out[1] + 0.0722 * out[2]


def contrast(fg, bg):
    """WCAG ratio. A see-through foreground is blended onto the background."""
    mixed = [f * fg[3] + b * (1 - fg[3]) for f, b in zip(fg[:3], bg[:3])]
    a, b = sorted((luminance(mixed), luminance(bg[:3])), reverse=True)
    return (a + 0.05) / (b + 0.05)


def check_mode(mode, tokens, pairs):
    problems = 0
    print(f"\n{mode}")
    for name, value in tokens.items():
        try:
            resolve(value, tokens)
        except KeyError as err:
            problems += 1
            print(f"  FAIL  {name}: {err.args[0]}")
    for pair in pairs:
        label = f"{pair['fg']} on {pair['bg']}"
        colors = []
        for key in ("fg", "bg"):
            try:
                raw = resolve(f"var({pair[key]})", tokens)
            except KeyError as err:
                print(f"  FAIL  {label}: {err.args[0]}")
                break
            color = parse_color(raw)
            if color is None:
                print(f"  FAIL  {label}: cannot read {raw}, check it another way")
                break
            colors.append(color)
        if len(colors) < 2:
            problems += 1
            continue
        if colors[1][3] < 1:
            problems += 1
            print(f"  FAIL  {label}: background is see-through, check it on its real surface")
            continue
        ratio, need = contrast(*colors), float(pair.get("min", 4.5))
        ok = ratio >= need
        problems += not ok
        # Round down so a near miss never prints as a pass.
        print(f"  {'pass' if ok else 'FAIL'}  {label}: {int(ratio * 100) / 100}:1 (needs {need:g}:1)")
    return problems


def scan(folder, token_file):
    print(f"\nRaw colors in {folder}")
    count = 0
    for path in sorted(folder.rglob("*")):
        if path.suffix not in EXTENSIONS or SKIP & set(path.relative_to(folder).parts):
            continue
        if path.resolve() == token_file.resolve():
            continue
        text = strip_comments(path.read_text(encoding="utf-8", errors="replace"))
        for number, line in enumerate(text.splitlines(), 1):
            for match in RAW.finditer(line):
                count += 1
                print(f"  FAIL  {path}:{number}: {match.group()}")
    if not count:
        print("  pass  none found")
    return count


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("tokens", type=Path)
    ap.add_argument("pairs", type=Path)
    ap.add_argument("--scan", type=Path)
    ap.add_argument("--light", default=":root")
    ap.add_argument("--dark", default='[data-theme="dark"]')
    args = ap.parse_args()
    if args.scan and not args.scan.is_dir():
        ap.error(f"{args.scan} is not a folder")

    css = strip_comments(args.tokens.read_text(encoding="utf-8"))
    pairs = json.loads(args.pairs.read_text(encoding="utf-8"))
    light = read_block(css, args.light)
    if not light:
        ap.error(f"no variables found under {args.light}")
    if not pairs:
        ap.error("the pairs file is empty")
    dark = read_block(css, args.dark)

    problems = check_mode("Light", light, pairs)
    if dark:
        problems += check_mode("Dark", {**light, **dark}, pairs)
    else:
        print(f"\nDark: not checked, nothing found under {args.dark}")
    if args.scan:
        problems += scan(args.scan, args.tokens)
    print(f"\n{problems} problem(s)" if problems else "\nAll checks passed")
    sys.exit(bool(problems))


if __name__ == "__main__":
    main()
