import os

# One line, alarm clock's own voice: 14 snoozes + hoodie + 7:02, twist ending.
LINE = "Sorry, after you snoozed me 14 times and buried me under last night's hoodie at 7:02, I assumed we were both calling in sick."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
