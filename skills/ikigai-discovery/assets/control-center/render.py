#!/usr/bin/env python3
"""Render a private offline dashboard or build a Sites worker from the bundled template."""
import argparse, base64, json
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def font_css():
    specs = [
        ("CompassText", "NotoHebrew.woff", "woff", "U+0590-05FF,U+FB1D-FB4F", 400),
        ("CompassText", "NotoLatin.woff", "woff", "U+0000-024F,U+2000-206F", 400),
        ("CompassText", "NotoHebrewBold.woff", "woff", "U+0590-05FF,U+FB1D-FB4F", 700),
        ("CompassText", "NotoLatinBold.woff", "woff", "U+0000-024F,U+2000-206F", 700),
    ]
    # Optional locally supplied display fonts. Do not redistribute without rights.
    for spec in [
        ("Signature", "signature.woff2", "woff2", "U+0590-05FF,U+FB1D-FB4F", 400),
        ("Signature", "Ikigai-Signature-Latin.woff", "woff", "U+0000-024F,U+2000-206F", 400),
    ]:
        if (ROOT / "fonts" / spec[1]).exists():
            specs.append(spec)
    rules = []
    for family, name, fmt, ranges, weight in specs:
        encoded = base64.b64encode((ROOT / "fonts" / name).read_bytes()).decode()
        rules.append("@font-face{font-family:%s;src:url(data:font/%s;base64,%s) format('%s');font-weight:%s;font-display:swap;unicode-range:%s}" % (family, fmt, encoded, fmt, weight, ranges))
    return "\n".join(rules)

def page(data):
    if not isinstance(data, dict):
        raise ValueError("Snapshot must be a JSON object")
    payload = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")
    return (ROOT / "dashboard.html").read_text().replace("__FONTS__", font_css()).replace("__SNAPSHOT__", payload)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("output", help="Output HTML or worker JavaScript path")
    parser.add_argument("--snapshot", help="Approved JSON snapshot; defaults to an empty dashboard")
    parser.add_argument("--worker", action="store_true", help="Build worker code with an empty initial page")
    args = parser.parse_args()
    if args.worker:
        if args.snapshot:
            parser.error("Do not embed personal data in deployed worker source")
        out = (ROOT / "worker-template.js").read_text().replace("__PAGE__", json.dumps(page({"language":"he"}), ensure_ascii=True))
    else:
        data = json.loads(Path(args.snapshot).read_text()) if args.snapshot else {"language":"he"}
        out = page(data)
    Path(args.output).write_text(out, encoding="utf-8")

if __name__ == "__main__":
    main()

