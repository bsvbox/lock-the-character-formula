"""Writes one reusable AI video formula that locks a character and voice."""

import os

FORMULA = """LOCK THE CHARACTER, LOCK THE LOOK (Pip, lantern keeper)
1. SHEET: front/3-4/side/back, 6 expressions, 4 poses, neutral light; pip_ref.png cited every shot.
2. ANCHORS verbatim: "Pip, 8, freckled round face, teal bob, gold hairpin, mustard raincoat, red scarf, brown boots, brass lantern, head:body 1:3, storybook, teal/mustard/red".
3. SHOT: [anchors]+[action]+[camera wide/med/close]+[warm dusk light]+[style]. Negative: "new face, extra fingers, outfit change, extra character, text, morphing".
4. CONTINUITY: fixed seed/scene; reference 0.7-0.85; LoRA if supported (15-25 crops, pip_keeper, 0.8). Wardrobe/prop/bg fixed. End N=start N+1.
5. VOICE: one profile (child, pitch+2, 145wpm), same TTS ID; dialogue first, lip-sync to it. Ambience -24dB, music -18dB ducked, SFX on action.
6. FINISH: 720p, upscale 2x, 24fps, denoise vs flicker, re-roll drift only. H.264 CRF16, AAC192k, -14LUFS.
7. FIX: drift>raise reference; outfit>repeat anchors; lip-sync>re-cut; flicker>denoise; voice>reuse profile."""


def main() -> None:
    text = FORMULA.strip()
    assert 1 <= len(text) <= 1000, len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
