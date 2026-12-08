import os

ENTRY = "SOL sweeps the $58.70 low one final time and bottoms at $58.35 as buyers defend $58.50 with a capitulation wick after the $60 breakdown."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
