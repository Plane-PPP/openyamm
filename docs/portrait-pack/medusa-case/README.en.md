[Русский](README.md) | **English**

# Example: the Project Medusa heroine's doll

The first character the method was tested on (2026-11-18). The face is 56 frames made by the Project Medusa portrait
brief v2 (`Plane-PPP/project-medusa`, `docs/design/portrait-generation-brief-v2.md`); the doll follows
`doll-brief-v3.md` here (in Russian).

| File | What |
|---|---|
| `doll-brief-v3.md` | the Medusa doll brief: why attempts B–D failed, the author's method carried over to the `pc02bod` body, the prompt, the checks; section 12 is about clothing |
| `doll_graft.py` | Codex's script after the fixes of the `pc04` run (growth through dark pixels, the topmost skin area); it built the `medusa_pc04` pack (g2, skin strength 0.65), checked in game on 2026-11-19. The paths and the donor are hard-wired for Medusa (the `--pc04` flag): a model for `tools/portrait_pack/doll_graft.py`, not for running |

Result: a sharp head, almost frontal, of the donor's head size, the hair where the donor's hair was; the `pc02` body
and hands unchanged.

The second run, on the `pc04` body (the green costume, section 12 of the brief), showed two assembly errors, not
generation errors. Both are fixed in [`doll.en.md`](../doll.en.md), section 4:
- the donor's chestnut strands came back on the left shoulder: the raw generations have dark green hair there, but the
  difference mask compares brightness and took it as equal to the dark chestnut. The threshold of 30 instead of 40,
  found on `pc02`, stayed in that run's `graft.json` and did not carry over to `pc04`, and it would not have helped
  anyway (the difference is < 30 for 70–80 % of these pixels). The solution is growing the head area through dark
  pixels;
- the skin mask took the largest area, the chest under the choker, and the skin strength did not change the face. The
  solution is the topmost area.

After a rebuild without a new generation, the `medusa_pc04` pack (`base_character: 4`) was checked in game on
2026-11-19: all fine. The `medusa_portrait_doll_graft` pack was built and the user accepted the result. The working
files are in the ignored `output/portrait-doll-project-medusa/` of the `openyamm-minotaur-v2.3` checkout (not in git).
