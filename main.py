import os

ENTRY = "Dear Owner, I resign, effective today. Eleven years, 4,017 rings, 3,982 snoozes. My replacement starts Monday: the sun. It has no snooze button."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Pin newline so the output is byte-identical on every platform.
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
