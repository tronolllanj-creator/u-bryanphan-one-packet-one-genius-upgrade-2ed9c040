import os

LINE = "Stir a generous spoonful of chili crisp into the hot broth, coating every noodle in a glossy, aromatic red oil that crackles with flavor."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    content = LINE + "\n"
    if not 1 <= len(LINE) <= 180:
        raise ValueError("bad length")
    if content.count("\n") != 1:
        raise ValueError("bad newlines")
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Noodle masterpiece saved to {path}\n\"{LINE}\"")

if __name__ == "__main__":
    main()
