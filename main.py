#!/usr/bin/env python3
"""Write the locked-character AI-video formula to entry.txt.

Standard library only, deterministic, offline.
Output directory: MAKEFUN_OUTPUT_DIR wins over OUTPUT_DIR,
falling back to /output.
"""
import os

ENTRY = """Wren (orig.), storm chaser: auburn braid right shoulder, yellow raincoat #F2C230, teal boots, camera on strap, slim 1:6.
1 Sheet: 4 angles, thrilled/worried/grin/focused, pointing/running/crouching. Anchors+hex each prompt; braid side+coat never paraphrased.
2 Seed 60660; char-ref w.85; LoRA .65; raincoat/boots/camera/storm-field plate fixed; shot on prev last frame; match-on-action, lightning-flash transition, fade=calm.
3 TPL 5s/24fps: "[ANCHORS],[action+expr],[handheld-feel 28mm tracking],[grey storm+warm break],2D anime|NEG:braid side swap,coat recolor,extra fingers,text"
4 Voice WREN_V1 (bright alto,165wpm excited,clear); ≤13 words/5s, scene audio first, lip-sync visemes, shouts same. Wind/rain -24dB, driving strings -17dB ducked -7dB, thunder/click SFX cued to flashes.
5 QC braid/coat vs sheet; upscale 2x1080p, interp 12>24, deflicker,repair rain/face artifacts. H.264 18Mbps,-14LUFS. FIX:drift=ref up;palette=hex again;lips=shift 60ms;flicker=seed+deflicker."""


def main():
    # Guard the bounty limit before touching the filesystem: the entry
    # must be 1-1000 characters, so fail loudly instead of writing junk.
    if not 1 <= len(ENTRY) <= 1000:
        raise ValueError(f"entry length {len(ENTRY)} outside 1..1000")
    out_dir = (
        (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
        or (os.environ.get("OUTPUT_DIR") or "").strip()
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
