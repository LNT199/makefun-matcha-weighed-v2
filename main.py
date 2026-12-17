import os

ENTRY = (
    "4g ceremonial matcha, 40g water at 75°C, 140g cold whole milk, "
    "10g honey, 120g ice. Sift matcha into a bowl, add the 75°C water, "
    "whisk in fast W strokes for 20 seconds until glossy with fine foam. "
    "Stir honey into the cold milk, fill glass with ice and milk, "
    "pour matcha slowly over the back of a spoon so it layers on top. "
    "Tip: 75°C, not boiling, keeps it sweet, not bitter."
)


def output_path():
    env = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if env:
        if env.endswith(".txt"):
            return env
        return os.path.join(env, "entry.txt")
    return "/output/entry.txt"


def main():
    path = output_path()
    try:
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
