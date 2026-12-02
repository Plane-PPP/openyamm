[Русский](faces.md) | **English**

# The face: 56 portrait frames

Reference to the [brief](README.en.md), stages B–C. A generalisation of the Project Medusa portrait brief v2: it
produced the heroine's set, which was accepted and works in game. Tool: `tools/portrait_pack/portrait_kit.py`.

## 1. How the original portraits are made

Measured on pc01–pc29 and 7pc01–7pc25:

- The head is seen through a **fixed soft egg-shaped window** that touches the bottom edge of the frame. The window is
  the same in every frame (silhouette IoU with 01 is 0.90–0.99): the head turns and nods inside it, its size does not
  change. The window drops only in 35 (by 25 % of the height) and 36 (by 52 %, the crown is visible).
- Under the chin many heroes have a short neck that runs into the bottom of the window. No shoulders, collarbones or a
  horizontal cut.
- The generator redraws the whole picture; it has no selection. So for expression frames `compose` takes **only** the
  eyes, the mouth or the face from the generated frame and pastes them into the master. The hair and silhouette stay
  the master's, pixel for pixel.
- Timings (`portrait_frame_data.txt`, unit 1/16 s): blink, speech, "no" and "yes" are 125 ms each. Any jump in size or
  tone between neighbouring frames shows at once.

## 2. Canvas and geometry (checked by `qa`)

Canvas **944×1264** (×8 of the game's 118×158), RGBA. The generator returns a picture of its own size; `compose` puts
it on the canvas, not the generator.

| What | On 944×1264 | Tolerance |
|---|---|---|
| Window | ellipse, centre (472, 640), semi-axes 430×622 | set by `compose` |
| Pupils | y 620 (49 %), x 330 and 614 | ±25 in y, ±30 in x |
| Nose tip | y 800, x 472 | ±40 |
| Mouth line | y 935 | ±40 |
| Chin | **FAIL** only outside y 1065–1245; reference by sex: women ≈ 1110 (`pc02`, `pc12`), men ≈ 1200 (`pc05` ≈ 1215, `pc09` ≈ 1200) | more than 45 from the reference: WARN |
| Neck | from the chin to the bottom of the frame, no shoulders or cut | gap under the neck ≤ 12 px |
| Hair | fills the window to its edges, the window cuts off the rest | — |

**The chin is set by the character's face, not by the framing.** `compose` puts the pupils at the canonical points,
that is, it scales the head by the distance between the pupils. Where the chin ends up depends on the face's
proportions: a long male face has it lower. A prompt cannot fix this: if the generator "raises the chin" by shrinking
the face, `compose` stretches it back by the pupils. Do not regenerate because of the chin. The references by sex
were measured with the grid on the game's originals (2026-11-19): women ≈ 1110, men ≈ 1200. The earlier tolerance
1110 ± 45 was taken from the female `pc02`, and the male originals `pc05` and `pc09` did not pass it.

## 3. Texts for the prompts

All three blocks go into the prompts word for word. The CHARACTER LOCK is built from `card.yml` (README, stage A)
once and does not change afterwards.

```text
CHARACTER LOCK — identical in every image:
<age> <sex> <race look>, <build and overall look>.
Face: <face shape, cheekbones, jaw, chin>. Eyes: <shape, iris colour, pupils>. Brows: <shape, colour>.
Nose: <shape>. Lips: <shape, colour>.
Skin: <tone in words and approximate hex>, <texture>.
Hair: <colour>, <length relative to the jaw and shoulders>, <parting, fringe or none>, <style>.
Marks: <scars, tattoos, freckles, scales …; each asymmetric mark names the side in the character's own terms
("on her own left cheek") and says it never mirrors>. Head accessories: <none, or exactly what>.
Short neck visible under the chin; the neck continues straight down and is cut off by the bottom edge of the
image (do not round it off or fade it out). No shoulders, no collarbones, no clothing<, no jewellery unless listed>.
```

```text
STYLE LOCK — identical in every image:
Late-1990s Might and Magic VIII party portrait, remastered: pre-rendered 3D CG head, smooth broad shading, clear
readable facial planes, restrained specular highlights, soft frontal studio light slightly from the upper left,
warm neutral tone. Not a photograph, not a painting, no brush strokes, no outline.
Front view, camera at eye level. The head fills a tall portrait frame: top of the hair near the top edge, pupils
just below the middle of the height, the face in its natural proportions, chin near the bottom of the frame, short
neck below it.
Transparent background. One head only: no sheet, no grid, no text, no frame, no guide lines, no shadow.
```

```text
NEGATIVE:
shoulders, collarbones, clothing, background scene, vignette, drop shadow, text, watermark, frame, border, guide
lines, sprite sheet, cartoon, anime, painterly, photo, dark moody lighting, different hairstyle, different face,
changed head size<, character-specific additions from card.yml negatives>.
Never use pure magenta #FF00FF or pure cyan #00FFFF.
```

## 4. The master, frame 01 (stage B)

Four candidates: four **separate** calls with the same prompt M. Attachments (no more than five):

1. the character's likeness: the user's picture or photo from `input/` (if there are several, the best front view; a
   second angle can replace item 3);
2. two original frames 01 of the same sex, ×4, from `$PACKS/_cache/reference/x4/`: women `pc02-01`, `pc12-01`; men
   `pc05-01`, `pc09-01`. For a non-human race replace one of them with frame 01 of a row of that race;
3. the layout guide `$PACKS/_cache/templates/layout-guide-944x1264.png` (proportions only).

Prompt M:

```text
Create ONE image: frame 01 (the MASTER) of a 56-frame RPG party portrait set. Every later frame is made from it.
[CHARACTER LOCK]
[STYLE LOCK]
Expression: calm neutral face, relaxed closed lips, eyes looking straight at the viewer.
The first attachment shows WHO this character is (a picture or photo of them): keep the face shape, eyes, brows,
nose, lips, hair, skin tone and marks recognisable, but render them as a late-1990s pre-rendered 3D game portrait,
not as a photo or painting, and do not copy its background, clothing, lighting or camera angle.
The original game portraits show ONLY the rendering style, the tall oval head framing that fills the image and how
a short neck sits under the chin; do not copy their faces or hair. The grey layout guide shows only proportions;
never draw its lines.
Do not: [NEGATIVE]
```

For each candidate: `portrait_kit.py grid` → pupils by the grid → `compose --kind master --pupils LX LY RX RY`. The sheet
for the user, `face/candidates/masters.png`: the four candidates at the game's 118×158 and ×2, beside the likeness
from `input/` and `pc02-01`/`pc05-01`, with the head brightness and window fill under each. **Stop 1.**

After the choice: `face/final/01.png`, and `face/final/landmarks.json` from `grid`:

```json
{"pupil_left": [330, 620], "pupil_right": [614, 620], "brow_y": 545, "nose_tip": [472, 800],
 "mouth_left": [380, 935], "mouth_right": [565, 935], "chin": [472, 1110]}
```

`regions`: the "eyes" and "mouth" areas do not touch the hair; `qa face/final --partial` gives FAIL 0.

## 5. Turnarounds (not frames: references for poses)

Four images with the master attached: the head turned 35° to the right of the image, 35° to the left, raised 15°,
lowered 25° (a view of the crown). They go into `face/turnarounds/` and are not part of the set.

## 6. The other 55 frames (stage C)

Directions are **as in the image**, as the viewer sees it. The reference for the strength of an expression or pose is
the same frame number of an original of the same sex: women `pc02-NN` (for 17–20 also `7pc05-NN`), men `pc05-NN`, ×4
from `_cache/reference/x4/`.

**Expressions and colour** (`eyes`, `mouth`, `face`, `head`). Attachments: `face/final/01.png`, the reference. Prompt E:

```text
Edit the attached master portrait. Return the SAME image: same person, same head position, size and angle, same
hair, same lighting and transparent background. Change ONLY the facial expression: <CHANGE>.
The second attachment is an original game portrait showing ONLY how strong this expression should be; do not copy
its face.
[CHARACTER LOCK]
Do not: [NEGATIVE]
```

For `head` (08, 09, 12, 54), instead of "Change ONLY the facial expression" write "Change the colour and surface of
the whole head as described, keep the outline". Assembly: `compose RAW --kind <kind> --master face/final/01.png --out
face/final/NN.png`. If the `registration score` is below 0.60, the generator changed the hairstyle or the tilt: repeat
with the sentence "the head and hair must be pixel-identical to the attached master" or narrow the kind (`face` →
`eyes`, then `mouth`).

**Poses** (`pose`). Attachments: the master, the matching turnaround from section 5, the reference. Prompt P:

```text
Create ONE image: frame NN of the same character's portrait set. The first attachment is the master frame of this
exact character: the same person, the same render style, lighting and head size.
[CHARACTER LOCK]
[STYLE LOCK]
Pose change (the only difference from the master): <CHANGE>. The head stays the same size and stays inside the same
tall oval framing; only its angle changes. The original game portrait attached shows ONLY the pose and its
strength; do not copy its face.
Do not: [NEGATIVE]
```

Assembly: `compose RAW --kind pose --master face/final/01.png --frame NN --out face/final/NN.png`. Make sequences in a
row and watch them as an animation at once: 25–29, 30–33, 34–36. Frame 36 is the same source as 35, assembled with
`--frame 36`.

Each call is a record in `face/prompts.jsonl` (frame, attempt, attachments, prompt, score, decision). At most four
attempts per frame; then the best one goes into the set and the frame onto the "to rework" list in
`face/review.md`.

### Table of frames

| No. | Engine | Kind | CHANGE (into the prompt) |
|---|---|---|---|
| 01 | Normal | master | prompt M |
| 02 | Cursed | face | gloomy cursed look: heavy half-lowered eyelids, eyes looking down, slight frown, faint grey shadows under the eyes |
| 03 | Weak | face | exhausted and weak: eyelids almost closed, sad drooping brows, mouth slightly open and slack |
| 04 | Sleep | pose | asleep: eyes fully closed, face relaxed, lips slightly parted; head rolled about 15° so the crown leans to the LEFT side of the image, chin slightly down |
| 05 | Fear | face | terrified: eyes wide open, eyebrows raised high, mouth open in a gasp |
| 06 | Drunk | face | tipsy: lopsided silly half-smile, unfocused half-closed eyes, light pink flush on the cheeks |
| 07 | Insane | face | manic: wide toothy grin, wild staring eyes, brows raised unevenly |
| 08 | Poisoned | head | poisoned: sickly yellow-green skin clearly yellower than normal, sweaty sheen, nauseous half-closed eyes, mouth slightly open |
| 09 | Diseased | head | diseased: red inflamed blotches and small pustules on the forehead and cheeks, puffy skin, one eye squinting, miserable |
| 10 | Paralyzed | face | paralyzed: frozen blank stare, eyes wide open and fixed, face completely slack |
| 11 | Unconscious | pose | unconscious: same head roll as frame 04, eyes closed, mouth slack, dark purple bruise around the character's own right eye (the eye on the LEFT side of the image) |
| 12 | Petrified | head | the whole head — skin, hair and anything worn on the head — is matte grey granite, no colour, eyes closed, serene |
| 13 | Blink | eyes | both eyes closed naturally, nothing else changes |
| 14 | Wink | face | the character's own right eye (LEFT side of the image) closed in a wink, faint playful smile at one mouth corner |
| 15 | MouthOpenRandom | mouth | lips slightly parted |
| 16 | PurseLipsRandom | mouth | lips pressed together and slightly pursed |
| 17 | LookUp | eyes | eyes looking up, upper eyelids raised, head unchanged |
| 18 | LookRight | pose | head turned about 15° toward the RIGHT side of the image, eyes looking further RIGHT |
| 19 | LookLeft | pose | head turned about 15° toward the LEFT side of the image, eyes looking further LEFT |
| 20 | LookDown | eyes | eyes looking down, upper lids lowered, pupils still visible (eyes NOT closed) |
| 21 | Talk | mouth | speaking, mouth slightly open as for "eh" |
| 22 | MouthOpenWide | mouth | speaking, mouth open as for "ah" |
| 23 | MouthOpenA | mouth | speaking with a slight smile, mouth open as for "ee", upper teeth visible |
| 24 | MouthOpenO | mouth | speaking, lips rounded as for "oo" |
| 25 | No, outermost | pose | head turned (yaw) about 35° toward the RIGHT side of the image, mild disapproval, mouth closed |
| 26 | No | pose | head turned about 15° toward the RIGHT side of the image, mild disapproval |
| 27 | No, centre | mouth | slight disapproving press of the lips |
| 28 | No | pose | head turned about 15° toward the LEFT side of the image, mild disapproval |
| 29 | No, outermost | pose | head turned about 35° toward the LEFT side of the image, mild disapproval |
| 30 | Yes, down | pose | head nodded DOWN about 12° (forehead toward the viewer), eyes still on the viewer, pleasant agreeable look |
| 31 | Yes | pose | head nodded down about 5°, pleasant agreeable look |
| 32 | Yes | pose | chin raised about 3°, pleasant agreeable look |
| 33 | Yes, up | pose | chin raised about 8°, pleasant agreeable look |
| 34 | AvoidDamage | pose | dodging: head pulled back and turned about 20° toward the RIGHT side of the image, brows knitted, mouth open |
| 35 | AvoidDamage | pose | ducking: head bowed forward about 25°, eyes open glaring up from under the brows |
| 36 | AvoidDamage | pose | the source of frame 35, `--frame 36` |
| 37 | DamageReceivedMinor | pose | hit: head knocked about 25° toward the LEFT side of the image and tilted, eyes squeezed, mouth open in a grimace, a little blood at the lip corner |
| 38 | DamageReceivedModerate | pose | hit hard: head knocked down and toward the RIGHT side of the image, eyes shut tight, bruise on the cheek, blood from the nose and lips |
| 39 | DamageReceivedMajor | pose | severe hit: head thrown back about 20°, mouth open in pain, purple bruises around one eye and the cheek, blood at the mouth |
| 40 | Smile | face | warm closed-mouth smile, friendly eyes |
| 41 | WideSmile | face | wide happy open smile showing upper teeth, eyes crinkled |
| 42 | Sad | face | displeased and sad: brows drawn together and down, mouth turned down, eyes lowered slightly |
| 43 | CastSpell | face | concentrating on a spell: eyes closed, brows slightly knitted, lips calm |
| 44 | Portrait41 | face | shocked pain: eyes wide, brows raised, mouth open in "ah!" |
| 45 | Portrait42 | face | wincing "ooh": lips pushed forward, brows raised, eyes half-closed |
| 46 | Portrait43 | face | puzzled: one eyebrow raised, the other lowered, lips pressed to one side |
| 47 | Portrait44 | face | pleading: eyes closed, brows raised in the middle, sad soft mouth |
| 48 | Portrait45 | face | smug: confident closed-mouth smirk, eyelids slightly lowered |
| 49 | Scared | face | alarmed shout: brows drawn down and together, eyes wide, mouth wide open yelling |
| 50 | Portrait47 | face | proud triumph: big bright open smile, eyes shining |
| 51 | Portrait48 | face | annoyed disappointment: scowl, brows knitted, mouth tight |
| 52 | Portrait49 | face | skeptical: eyes glancing toward the RIGHT side of the image, one eyebrow raised |
| 53 | Portrait50 | face | angry glare: brows low, eyes narrowed, lips tight |
| 54 | Portrait51 | head | straining with effort: face flushed red, teeth clenched and bared, eyes squeezed nearly shut |
| 55 | Portrait52 | face | cheerfully drunk laugh: big open laughing smile, happy eyes, light pink cheeks |
| 56 | Portrait53 | face | surprised awe: eyes wide, brows high, mouth open round "oh!" |

In total: master 1; eyes 3 (13, 17, 20); mouth 7 (15, 16, 21–24, 27); face 23; head 4 (08, 09, 12, 54); pose 17
(04, 11, 18, 19, 25, 26, 28–35, 37–39) and 36 from the source of 35.

## 7. Checking the set

`portrait_kit.py qa face/final --reference $PACKS/_cache/reference` → **FAIL 0**. What is checked: 56 files 944×1264
RGBA, no `#FF00FF`/`#00FFFF`, nothing outside the window, the master's geometry (section 2), the hair and outline of
expression frames match 01, silhouette IoU ≥ 0.90, area and tone within tolerance, 35/36 lowered, 08 yellower, 09
redder, 12 grey, 54 flushed. The master's brightness of 95–125 assumes fair skin: for dark skin a WARN is acceptable
and must be explained in `review.md`.

Sheets in `face/final/qa/`: `sheet-game-size.png`, `sheet-x2.png`, `diff-vs-01.png`, `anim-*.gif` with the game's
timings.

`face/review.md`: yes/no answers with frame numbers; redo every "no":

1. On `sheet-game-size.png`, are all 56 frames the same character (face, eyes, skin, hairstyle, marks)?
2. Are the marks (scars, tattoos, jewellery) in their places and not mirrored in turned frames?
3. Does each expression read at 118×158 as clearly as the original under it?
4. `anim-blink`, `anim-talk`: do only the eyelids or the mouth move, without flashes or shifts?
5. `anim-no`, `anim-yes`: smooth, without jumps in size, the same face as in 01?
6. `anim-dodge`: does the head go down past the edge of the window and come back without a sideways jerk?
7. `anim-damage`: does the damage grow from 37 to 39, without the head leaving the window?
8. Does 18 look to the right of the image and 19 to the left; does 52 glance to the right?
9. Is there no seam along the edge of the pasted area: no halo, no step in tone at the brows and mouth?
10. Are shoulders, clothing, background, text and guide lines nowhere to be seen; is the bottom the soft edge of the
    window?
11. Is the tone of 01 no darker than the originals, and does the face not get lost on the dark HUD frame?
12. Is the likeness to the image in `input/` kept in all frames, not only in 01?
