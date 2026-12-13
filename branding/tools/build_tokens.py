"""Write docs/assets/css/tokens.css from branding/brand-tokens.json.

Standard library only. Run from anywhere: python3 branding/tools/build_tokens.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "branding" / "brand-tokens.json"
TARGET = ROOT / "docs" / "assets" / "css" / "tokens.css"


def main():
    tokens = json.loads(SOURCE.read_text(encoding="utf-8"))
    lines = [
        "/* Generated from branding/brand-tokens.json by branding/tools/build_tokens.py. Do not edit by hand. */",
        f"/* Tokens {tokens.get('version', '?')}: {tokens.get('status', '')} */",
        ":root {",
    ]
    for name, entry in tokens["colors"].items():
        lines.append(f"  --npl-{name}: {entry['value']};")
    for role, entry in tokens["fonts"].items():
        lines.append(f"  --npl-font-{role}: \"{entry['family']}\", {entry['fallback']};")
    lines.append("}")
    TARGET.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {TARGET.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
