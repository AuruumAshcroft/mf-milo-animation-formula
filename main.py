"""Scene-Locked: The Milo Animation Formula (revised).

Writes the entry text to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Python standard library only.
"""

import os
import tempfile

ENTRY = (
    "MILO AND THE RAIN LANTERN: every scene = [CHARACTER LOCK]+[SCENE]+"
    "[SOUND LOCK]+[VISUAL LOCK]. CHARACTER LOCK (verbatim): Milo, small "
    "orange tabby, round head, big amber eyes, white chest patch, short "
    "tail with dark tip, soft 3D fur, head:body 1:1.5. SOUND LOCK "
    "(verbatim): music-box piano, C major, 72 BPM; rain -18 dB; lantern "
    "hum, low drone; warm narrator close-mic. WORKFLOW: 1) lock sheet: "
    "3-view, palette #2E4A6B/#F2A93B/#FFF3D6. 2) Veo 3 image-to-video, seed "
    "42, same first frame, 8s, 24fps, 9:16. 3) drift check vs lock sheet; "
    "redraw if markings/proportions differ. 4) CapCut edit, Audacity mix, "
    "-14 LUFS. SCENES: 1) Rainy street, Milo alone. 2) Alley, shop glow, "
    "Milo walks to it. 3) Milo finds lantern, amber light flickers then "
    "steadies on his face, close-up. 4) Hum rises as rain fades, Milo "
    "carries lantern home, tracking. 5) Dawn, glow lingers, Milo asleep. "
    "VISUAL LOCK: blue rain vs amber lantern, teal shadows, amber "
    "highlights, eye-level, slow push-in, 35mm."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 1000:
        raise SystemExit(
            "entry must be 1-1000 chars, got %d" % len(ENTRY)
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    fd, tmp_path = tempfile.mkstemp(
        dir=out_dir, prefix=".entry-", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)
        os.replace(tmp_path, path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
