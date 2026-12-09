import os

ENTRY = (
    "15ml EDP: orange 3, mandarin 2, bergamot 2, orange blossom 2; "
    "Turkish rose 3, jasmine 2, ylang-ylang 2, mimosa 1; "
    "patchouli 2, white musk 2, vanilla 2, vetiver 1, tonka 1, opoponax 1 "
    "in 12ml alcohol. Macerate 21d, filter. Patch-test; avoid eyes/flame. "
    "Citrus, rose-jasmine, musk."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
