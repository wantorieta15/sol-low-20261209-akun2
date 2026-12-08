import os

ENTRY = "SOL sweeps the $58.70 low one final time and bottoms at $58.35 as buyers defend $58.50 after losing the $60 level."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
