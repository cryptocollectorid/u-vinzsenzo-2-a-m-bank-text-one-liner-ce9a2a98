import os

ENTRY = "2:07 a.m. alert: -$212.00 for a haunted doll. Balance: $6.47. Hi, it's your account \u2014 she better pay rent Friday, because I can't."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
