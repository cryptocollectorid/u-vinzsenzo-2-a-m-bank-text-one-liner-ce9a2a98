import os

ENTRY = "2:07 a.m. alert: -$212.00 HAUNTED DOLL. Balance: $6.47. Hi, it's your account. She pays rent Friday or I close us both. Reply STOP to exorcise."

assert "\n" not in ENTRY and len(ENTRY) < 180, "entry must be one line under 180 chars"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
