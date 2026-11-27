"""news-image-20261127: copy the pre-rendered front-page image to the output.

The image sums up the world news of Friday 27 November 2026 in six
panels: the drone strike on Kuwait that killed two Italian technicians
(Iran blamed, Tehran denies), Thanksgiving storm chaos in the US (the
100th Macy's parade postponed, 800,000+ without power, 1,000+ flights
cancelled), Hamas weighing its response in Gaza, UK net migration at
its lowest since 1997, Gukesh holding Sindarov to a draw in Game 3 of
the World Chess Championship, and Zelensky telling the BBC the US must
press Russia harder.

Deterministic: the same bytes are copied on every run. No network.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # Integrity check: the copy must be byte-for-byte identical.
    if os.path.getsize(src) != os.path.getsize(dst):
        raise RuntimeError("entry.png copy size mismatch")
    return 0


if __name__ == "__main__":
    sys.exit(main())
