import os

TEXT = """FORMULA (swap brackets only): Studio e-commerce photo of [PRODUCT], [ANGLE: centered 3/4 front, eye-level], [LENS: 85mm, f/8, sharp front-to-back], [LIGHTING: diffused softbox 45° left, white fill right, rim light behind], [BACKGROUND: seamless pure-white sweep, soft contact shadow], [STYLE: clean premium catalog, true color, square, fills 80% frame, no props/hands/text/distortion].
EXAMPLE: Amber glass serum dropper bottle, white label, centered 3/4 front at eye level, 85mm f/8 sharp front-to-back, diffused softbox 45° left, white fill right, rim light tracing glowing glass edges, seamless pure-white sweep, soft contact shadow, clean premium true-color square shot filling 80% frame, label legible, no props, hands, text or distortion.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
