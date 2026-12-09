import json, os, pathlib, sys

CONFIG = {
    "entry": "entry.txt",
    "limit": 199,
    "mode": "cat-review-one-line",
    "bounty": "u-azazex-your-cat-s-one-line-review-of-your-life-101bca70",
}


def load_line():
    here = pathlib.Path(__file__).resolve().parent
    raw = (here / CONFIG["entry"]).read_bytes()
    text = raw.decode("utf-8").replace("\r\n", "\n").strip()
    return text


def audit(text):
    if not text or not text.strip():
        raise SystemExit(json.dumps({"ok": False, "why": "blank entry"}))
    if len(text) > CONFIG["limit"]:
        raise SystemExit(json.dumps({"ok": False, "why": "too long", "chars": len(text)}))
    return len(text)


def ship(text):
    dest = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    dest.mkdir(parents=True, exist_ok=True)
    (dest / CONFIG["entry"]).write_bytes(text.encode("utf-8"))
    return dest


def main():
    line = load_line()
    chars = audit(line)
    out = ship(line)
    print(json.dumps({
        "ok": True,
        "mode": CONFIG["mode"],
        "chars": chars,
        "limit": CONFIG["limit"],
        "copied_to": str(out),
        "bounty": CONFIG["bounty"],
    }))


if __name__ == "__main__":
    main()
