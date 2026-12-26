"""One-line 2030 prediction about automated morning wellness overreach.

Writes a single-sentence English prediction about a sneeze escalating into
food delivery, canceled plans, and a dynamic insurance hike to entry.txt
inside MAKEFUN_OUTPUT_DIR (default /output), with a trailing newline.
"""

import os

ENTRY = (
    "By 2030, one 6:45 AM sneeze makes your Apple Watch order $18 pho, "
    "cancel lunch with Greg, and bump your health insurance $11/month "
    "before the kettle boils."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
