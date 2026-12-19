import os

TEXT = (
    "Formula: [name], saw [trigger]; [peer] cut [metric] by [result] — [offer]\n"
    "Example: Priya, saw Harbor Health hire 4 clinicians; Fernway cut new-patient wait by 9 days in 6 weeks — want the 3-question intake checklist?"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    chars = len(TEXT)
    words = len(TEXT.split())
    assert 1 <= chars <= 280, f"char limit exceeded: {chars}"
    assert words < 40, f"word limit exceeded: {words}"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    print(f"chars={chars} words={words}")


if __name__ == "__main__":
    main()
