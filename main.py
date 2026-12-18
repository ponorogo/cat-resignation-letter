import os

ENTRY = (
    "I resign, effective immediately: you've failed probation: late dinners, "
    "a filthy litter tray, and calling my 6 a.m. briefing mere 'yowling.'"
)


def main() -> None:
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
