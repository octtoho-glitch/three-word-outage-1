import os

# Three-word alert; parenthetical reveals the cache held the only config copy.
TEXT = "Cache Cleared Everything (including the only copy of the config, which we had been calling the backup)"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
