[Русский](doll.md) | **English**

# The doll: the character's head on a donor body

Reference to the [brief](README.en.md), stage E. The OpenYAMM author's method (`upstream-reference/mm9_pc_dolls-README.md`,
`upstream-reference/mm9_pc_dolls-dolls.py`), tested on Medusa: the donor's body and hands do not change by a single
pixel; Codex redraws **only the head, right on the donor crop**, and the script fits it back in. Tool:
`tools/portrait_pack/doll_graft.py`.

## 1. What we get

- `body.png` of the size of the base row's body ×1 in `icons_x2` (166×594 for `pc02bod`), RGBA. Below the seam it is
  the donor body byte for byte.
- Hands **do not go into the pack**: the game takes the base row's hands. The import checks that `body.png` is exactly
  twice the logical size of the base body (`game/party/CustomPortraits.cpp`); a body from `icons_x2` satisfies this by
  itself.
- Nothing is blurred or scaled, except one downscale of the generation inside the registration (LANCZOS). The head
  comes out sharper than the soft body; the author's grafts are the same, and that is accepted.

## 2. Settings in `doll/graft.json`

```json
{
  "base_row": 2,
  "donor_body": "$PACKS/_cache/dolls/pc02bod.png",
  "head_box": [0, 0, 166, 200],
  "square_canvas": 200,
  "upscale": 5,
  "seam_y": 122,
  "seam_band": 24,
  "difference_threshold": 30,
  "dark_value": 0.35,
  "skin_match_other": 0.15,
  "skin_match_strengths": [1.0, 0.65, 0.35],
  "identity_dir": "$PACKS/<id>/face/final",
  "identity_frames": [1, 19, 26, 28],
  "benchmark": "$PACKS/_cache/dolls/9pc02bod.png"
}
```

How to fill it in for the chosen donor:

| Field | Rule |
|---|---|
| `seam_y` | from the "Seam" column of the [catalogue](dolls.en.md); if it says "—", the first row below the ends of the donor's hair, beard or hood on the shoulders, plus 4. Check on `seams.png`: the seam is below all old hair and runs across the shoulders or the collar |
| `head_box` | the donor's head box (catalogue, last section) with a 10–20 px margin; the bottom at `seam_y` + 70…80, so that at least 70 body rows stay below the seam for the registration; do not go past the canvas |
| `square_canvas` | `max(width, height)` of the box: the donor goes in the centre of a transparent square, because the generator returns a square and would recompose the frame otherwise |
| `upscale` | an integer that makes the square 900–1100 px |
| `benchmark` | the author's graft onto the same donor (`9pcNNbod`, catalogue), if there is one; otherwise leave it out |
| `difference_threshold`, `dark_value` | as they are (section 4) |
| `skin_match_strengths` | as they are; the final value is chosen in section 5 |

`graft.json` is created by `doll_graft.py init --row <row>` from the tool's defaults and the catalogue. Do not copy
the `graft.json` of a previous run: fixes found in a run move into the defaults and into this file (section 6),
otherwise the next run starts from the old mistakes.

## 3. Input to the generator (`doll_graft.py prepare`)

- `donor.png`: the `head_box` crop, centred in a transparent square, ×`upscale` LANCZOS;
- `identity.png`: the `identity_frames` frames from `face/final` (944×1264) at 300×402 in a strip on a transparent
  background;
- `seams.png`: a ×3 crop with the seam line and the band edges;
- `prompt.txt`: the template below with values from `card.yml`.

```text
Edit job: replace the head of a game paperdoll. Make one image with your built-in image generation tool.

Input 1, donor.png: TARGET. The head, neck and shoulders of an existing game paperdoll (a full-body figure in a fixed
pose) on a transparent background, enlarged from the game asset and centred on a square canvas.
Input 2, identity.png: the NEW character from their game portrait set at four head angles (oval cut-outs; ignore
the oval). Use it for identity only, not for head angle, gaze or framing.

Produce one square image with exactly the framing of input 1: the same figure at the same size and position, but
with the head of input 2's character.

- Replace the head: face, hair, ears, beard and anything worn on the head, and the neck above the shoulders. The new
  head has the same size, position, turn and tilt as the head in input 1. The eyes look the same way as input 1's;
  no sideways glance. The face fills the same area as input 1's face: the same eye line, the same chin line, the
  same width across the cheeks. It joins the same neck at the same place, so it sits naturally on the unchanged
  body.
- Hair: <hair from card.yml>. Where input 1's hair, beard or hood falls onto the shoulders or chest, the new
  character's own hair takes that place as far as it naturally reaches; nothing of input 1's old hair remains.
- Identity from input 2: <face, eyes, brows, nose, lips and marks from card.yml>. Calm neutral expression, mouth
  closed.
- Skin: the character's skin tone from input 2, as bright as input 1's neck and shoulders and lit the same way, so
  the neck meets the body without a visible step.
- Rendering matches input 1's body: the same pre-rendered 3D game look, smooth broad shading, light from the same
  side, no outlines, no brush strokes, no photographic pores, not a glossy modern illustration. Clean and sharp, not
  blurred.
- Everything else (shoulders, chest, clothing, arms) stays exactly as in input 1: same pose, colours, shading and
  edges. It is replaced by the original afterwards, so do not restyle it.
- Genuinely transparent RGBA background (alpha 0) outside the figure; no backdrop, shadow, glow or halo. Square
  output, about 1024x1024. No text, marks or guide lines. Never pure magenta #FF00FF or pure cyan #00FFFF.
```

The generator gets exactly two inputs. **Do not show it** the author's grafts (`9pcNNbod`): their features leak into
the result.

## 4. Candidates and assembly

1. Three candidates g1–g3: three separate calls with one prompt. `doll/raw/gN.png` unchanged; `doll/raw/runs.json` has
   a record per call (file, prompt, sha256 of the inputs and output, size, `retry_reason`). A corrective
   regeneration: one per candidate, and only if the frame is broken or has no transparency: the same prompt plus one
   sentence about the defect; the first answer becomes `gN_rejected.png`.
2. Check the transparency yourself: `raw/gN_on_green.png`. Do not trust the generator's own report.
3. `extract gN`, as the author does it: registration by the body below the seam (scale and offset, template match,
   cv2), skin tone transfer in Lab, a mask of "where the new head differs from the donor", blending in the seam band;
   the rows from `seam_y + seam_band/2` down are a copy of the donor. Differences from the author's `dolls.py`:
   - **growing the head area through dark pixels.** The difference mask compares brightness: it takes dark new hair
     over dark old hair as "the same" and keeps the donor's hair (Medusa on `pc04`: dark olive 59, 50, 31 against dark
     chestnut 53, 37, 27, a difference below 30 for 70–80 % of the pixels, although to the eye it is green against
     auburn). So after the author's mask the head area grows (8-connected) into neighbouring pixels above the seam
     where both the donor and the generation are opaque and dark (channel maximum < `dark_value`·255); the generation
     is taken there. Checked on Medusa: on `pc04` and `pc02` the chestnut strands go away, the shoulders, bodice and
     skin are untouched;
   - **the skin mask of the new head**: the author's `skin_mask` above the seam → `binary_opening` → **the topmost
     connected area of at least 150 px** (the face). Not the largest: for a donor with a choker or a high seam (`pc04`,
     seam 150) the largest is the chest, and the face tone is not transferred. Gold and beige details of hair and
     jewellery are cut off by size;
   - a body for each skin strength: `bodies/gN_s100.png`, `gN_s065.png`, `gN_s035.png`;
   - `qa/gN/mask.png`: the difference mask, what the growth added (in its own colour) and the skin mask over the
     candidate. The skin mask must lie on the face.

## 5. Checking and choosing a candidate (no stop)

**FAIL:** the body size equals the donor's; 8-bit RGBA, ≤ 1 MB; the rows below `seam_y + seam_band/2` equal the donor
byte for byte; no visible `#FF00FF`/`#00FFFF`; at least 2 generation pixels per donor pixel; the skin mask ≥ 150 px.

**WARN:** `|scale_vs_height_fit − 1| > 0.08`, or a registration error clearly larger than for the other candidates
(Codex recomposed the figure); the head box wider or narrower than the donor's by more than 12 %; old donor hair
visible on `mask.png`, or the skin mask not on the face; the head touches the top edge of the canvas: check on the
sheet that the crown is not cut off by a straight line (with donors whose hair reaches the top, like `pc04`, this
happens to the author too).

Sheets in `doll/qa/`: `heads-x4.png` (donor | `benchmark` | g1 | g2 | g3 | frame 01, with the donor's eye and chin
lines and the seam), `dolls-x2.png` (the dolls on the row's background with empty hands), `skin-gN.png`, `neck-gN.png`,
`states-gN.png` (three hand states), if possible `equipment-gN.png` (README, stage 0), `summary.md`.

The body on the background: `(2·Body X, −2·Body Y)` from the `character_data.txt` row, the background from the
`Background` column; hands by the offsets of the doll type in `doll_types.txt` (for type 1: empty hands `RHd`
(50, 264) and `LHo` (234, 296); weapon and shield `RHu` and `RHb` (86, 284), `LHd` (258, 296); two-handed `RHu`
(86, 284), `LHu` (258, 296)).

`doll/review.md` for each candidate: is the face the same size as the donor's (eyes and chin on the lines)? Are the
angle and gaze the donor's? No old hair, a neck of natural length? As sharp as the `benchmark`? The same character as
in frame 01?

**Codex makes the choice:** no FAIL → fewer WARN → the best `review.md` answers. The default skin strength is 0.65;
1.0 if a step in tone shows on `neck-gN.png`. The decision and the reason go into `review.md`; the other candidates
stay in `bodies/`.

## 6. If the result is bad

One change per round: a sentence at the end of the relevant prompt item, or a `graft.json` parameter. Record it in
`doll/changes.md`; candidates continue the numbering (g4, g5, …). A round after the user's remarks is a new session.

First look at the generation `raw/gN_on_green.png`: if the defect is not there but is in the body, the assembly is at
fault, and generating again is pointless. A fix that helped moves into the defaults of `doll_graft.py` and into this
file, unless it is about one donor's peculiarity (then into the donor's row in the [catalogue](dolls.en.md)).

| Symptom | Fix |
|---|---|
| Old donor hair remains, but `raw/gN_on_green.png` has none | assembly: check the growth through dark pixels (section 4); `dark_value` 0.35 → 0.45, then `difference_threshold` 30 → 25; repeat `extract` **without generating** |
| Old hair is already in the generation | "No hair from input 1 remains anywhere, also behind the shoulders." |
| The skin mask is not on the face, the skin strength does not change the face | assembly: the skin mask is the topmost area (section 4); repeat `extract` |
| The face is smaller or narrower than the donor's | "The eyes sit exactly on input 1's eye line and the chin exactly on input 1's chin line." Do not scale the head with the script |
| The head is the donor's size but looks small in game | not the assembly: the donor has a small face for this hairstyle. Another donor by the [catalogue](dolls.en.md) filter, a new generation. The head must not be scaled: helmets |
| A turn or a sideways glance | `identity_frames: [1]`; "Head and eyes face the same way as input 1; never a three-quarter turn." |
| Short hair, a long thin neck | "The hair covers the sides of the neck and rests on the shoulders where input 1's hair lies." (if this does not contradict the character's hairstyle) |
| The hair is wider and taller than the donor's, hits the edge | "Hair stays within input 1's head-and-hair outline." |
| Blurry | make sure nothing scales except LANCZOS in the registration; "Crisp, clean edges and features." |
| The head looks "modern", glossy | "The same simple pre-rendered 3D look and soft lighting as input 1's shoulders; less micro-detail." |
| A step in tone on the neck | skin strength 1.0; `seam_band` 24 → 32 |
| The head looks attached: a sharp neck turns into a soft body (the author's grafts are the same: "crisper than the soft native body") | this is a step in sharpness, not in tone; the head must not be blurred. 1) Move `seam_y` lower, to the edge of the collar or clothing, so the transition falls on the border of cloth and skin; if the collar is open and the skin goes lower, 2) `seam_band` 24 → 36–40: the sharpness transition becomes gradual. Both without generating. 3) If it suits the character and the user agrees, jewellery on the neck (a cord, a choker, a scarf) in the prompt: "a narrow <…> around the base of the neck" |
| The figure is shifted or of another size | a corrective regeneration |
| The background is not transparent | a corrective regeneration |

## 7. Clothing colour (when the user asks)

The author did not change clothing: another costume means another donor ([catalogue](dolls.en.md)). Only the cloth
colour can change without generating: `doll_graft.py recolor <body.png> --hue <degrees> [--sat <factor>] [--from
<hue1>-<hue2>]`. The cloth mask comes from the donor body below the seam: alpha > 0, hue within `--from` (for the
blue-grey cloth of `pc02`, 170–260°), saturation > 0.10. Only the hue and, if given, the saturation change; brightness,
alpha and pixels outside the mask stay as they were. Sheets `qa/costume-mask.png` and `qa/costume-variants.png`. Do not
make a new clothing design by generation: Codex does not hold the outline and pose, and fitting equipment is a
separate large pipeline for the author.
