[Русский](README.md) | **English**

# A portrait and doll pack from a picture: a brief for Codex

Version 1, 2026-11-18. From a picture, a photo or a description of a character, Codex makes a pack for the
**Add Portrait...** button of party creation: 56 face frames and a doll (a body with the character's head). The method
was tested on the Project Medusa heroine: the face (portrait brief v2) and the doll on the `pc04` body
(`medusa-case/`) were checked in game on 2026-11-19.

| File | What |
|---|---|
| `README.en.md` (this one) | order of work, stops, rules |
| [`faces.en.md`](faces.en.md) | the face: geometry, prompts, the table of 56 frames, checks |
| [`doll.en.md`](doll.en.md) | the doll: head graft onto a donor body, prompt, checks, fixes |
| [`dolls.en.md`](dolls.en.md) | catalogue of base characters (bodies) for the question to the user |
| `upstream-reference/` | material by the OpenYAMM author: the MM9 doll method, lessons of generating with Codex |
| `medusa-case/` | a successful example: the Medusa doll brief and the script it was built with |
| `tools/portrait_pack/portrait_kit.py` | assembling face frames into the window and checking the set |
| `tools/portrait_pack/doll_graft.py` | head graft onto a body (written at stage 0) |
| `tools/make_portrait_package.py` | the pack maker for the import |
| `devdocs/CUSTOM_PORTRAITS.md` | the pack format and what the game's import checks |

## 1. Result

A pack folder and zip: `portrait.yml` (`id`, `name`, `base_character`), `01.png … 56.png` 118×158 RGBA, and
`doll/body.png` of the size of the base row's body. The game's import (`game/party/CustomPortraits.cpp`) accepts
such a pack: frames 118×158 8-bit RGBA, the body exactly twice the logical size of the base row's body, each file
≤ 1 MB, hands optional. The portrait is offered in party creation wherever its base row is (race, classes, world).

## 2. Where things are

| What | Where | In git |
|---|---|---|
| Brief, catalogue, tools | a separate OpenYAMM worktree `$REPO` = `/home/plane/projects/openyamm-portraits`, branch `portrait-pack` (sparse: only `docs/portrait-pack/`, `tools/portrait_pack/`, the pack maker, data tables) | yes |
| Input pictures and photos, generations, sheets, packs | `$PACKS` = `/home/plane/projects/portrait-packs` | **no**: the folder is outside every repository |

**Working alongside other agents.** Portrait sessions start in `$PACKS` and read the brief and scripts only from
`$REPO`, a worktree where nobody edits engine code. Upstream ports and other code work happen in their own worktrees
(`openyamm-minotaur-*`, `openyamm-mapstudio` …), so merges and branch switches do not touch the portraits. Changes to
the brief and tools are commits to the `portrait-pack` branch from `$REPO`, not in other agents' working copies.
Shared by everyone: git objects (do not use `git stash`), the `safe-heavy-run` lock (portrait scripts use the light
profile and do not get in the way of heavy builds), `~/.codex/generated_images`. Several portrait sessions at once
are fine if the characters differ; stage 0 is one session.

Why not a folder inside the repository: a worktree for a new engine version is created afresh, and the folder would
disappear with the old one; `git clean -X` deletes ignored files; outside the repository photos and generations
cannot be committed even by accident. If a folder in the repository is really needed, use `output/portrait-packs/`
(already in `.gitignore`), with these caveats.

```text
$PACKS/
  _cache/templates/    window and face layout (portrait_kit.py mask)
  _cache/reference/    original portraits: pcNN-NN.png 118×158 and x4/ 472×632
  _cache/dolls/        bodies, hands, backgrounds of base rows, the author's grafts 9pcNNbod
  _venv/               Python: pillow numpy scipy opencv-python-headless
  <id>/
    input/             the user's pictures and photos, only here
    card.yml           character description
    log.md             the user's answers at the stops, and decisions
    face/              raw/ candidates/ turnarounds/ final/ (01–56, landmarks.json, qa/) prompts.jsonl review.md
    doll/              graft.json donor.png identity.png seams.png prompt.txt raw/ bodies/ qa/ review.md
    package/<id>/ and package/<id>.zip
```

**Photos of real people.** Only with the consent of the person in the photo. The photo goes to the image generator
(no likeness otherwise) and nowhere else. The photo and everything made from it stay only in `$PACKS/<id>/`;
whether to share the pack is the user's decision.

## 3. Rules for Codex

1. Write only to `$PACKS/<id>/` and `$PACKS/_cache/`; to the repository only at stage 0 (`tools/portrait_pack/`).
   Commit nothing without the user's word.
2. Only `portrait_kit.py` and `doll_graft.py` change pixels. **Forbidden:** blurring, downscaling and upscaling,
   drawing with polygons or a brush, retouching generations, editing the donor body below the seam, editing hands.
3. Generation uses Codex's built-in tool: **one call, one candidate or frame**; the prompt comes from the templates
   in `faces.en.md` and `doll.en.md` with values from `card.yml`; attachments exactly as specified (no more than
   five). Save the answer unchanged and log it (`prompts.jsonl`, `runs.json`).
4. A corrective regeneration: one per frame or candidate, and only for a broken frame or broken transparency; the
   first answer is kept as `_rejected`. Do not trust the generator's own report about transparency: check the alpha.
5. If a step fails (a tool error, an empty mask, registration does not converge), stop and write what failed and
   why. Do not invent workarounds.
6. Do not overwrite earlier attempts: new ones continue the numbering. A fix is one change per round, following the
   tables in `faces.en.md` (section 6) and `doll.en.md` (section 6), recorded in `changes.md`. Before generating
   again, look at the raw generation: if the defect is not there, the assembly is at fault and the script gets
   fixed. A fix that helped moves into the tool's defaults and into the reference (`faces`, `doll`, `dolls`), not
   into the settings of a single run.
7. Scripts run through `safe-heavy-run run --profile light -- $PACKS/_venv/bin/python …`; for `qa` of a whole set,
   if light (512 MiB) is not enough, without `--profile`. Do not raise limits (`/home/plane/AGENTS.md`).

## 4. Stage 0, once: tools and cache

Start the session in `$REPO` with write access to `$PACKS` (`codex --add-dir /home/plane/projects/portrait-packs`, or
approve writes when asked).

1. `$PACKS/_venv` with `pillow numpy scipy opencv-python-headless`, permanent, not in `/tmp`. Create it with a Python
   that has the `venv` module: here `/home/plane/.local/bin/python3.11 -m venv $PACKS/_venv` (a uv build; the Medusa
   doll venv was made with it). Ubuntu's system `python3` without the `python3.X-venv` package cannot create an
   environment: do not install system packages; take a Python from uv (`uv python install`) or another one with
   `venv`.
2. `tools/portrait_pack/portrait_kit.py` (as in Medusa): remove the default paths to `project-medusa`, everything
   becomes an argument; add `fetch-reference --prefix pc02 [--frames 1-56] --out $PACKS/_cache/reference` (frames
   118×158 and ×4 LANCZOS in `x4/`).
3. `tools/portrait_pack/doll_graft.py`, following `upstream-reference/mm9_pc_dolls-dolls.py` and
   `medusa-case/doll_graft.py` (everything there is hard-wired for Medusa) and `doll.en.md`. Commands:
   `fetch-row <row>` (body, six hands and background of the row into `_cache/dolls/`), `catalog-sheet --rows …` (the
   sheet of bodies for stop 2), `init --row <row>` (`graft.json` from the defaults and the catalogue), `prepare`,
   `extract gN`, `qa`, `recolor`, `package gN sXXX` (the chosen body → `package-doll/body.png` → the pack maker with
   the row's `--base-character`). All paths come from `--work $PACKS/<id>/doll` and `graft.json`, the prompt from the
   template in `doll.en.md` with values from `card.yml`.
4. Where to take game art from: `GIT_NO_LAZY_FETCH=1 git cat-file -p HEAD:assets_dev/engine/icons_x2/<name>.png` if
   the object is in the clone; otherwise
   `https://raw.githubusercontent.com/pjasicek/openyamm/master/assets_dev/engine/icons_x2/<name>.png` (lower-case
   names; several parallel downloads with `curl --http1.1`, see `/home/plane/AGENTS.md`). Do not pull missing objects
   with `git checkout` (partial clone).
5. Cache: `portrait_kit.py mask --out $PACKS/_cache/templates`; the whole `pc02`, `pc05`, `7pc05` sets and frames 01 of
   `pc09`, `pc12` (available locally in `/home/plane/projects/project-medusa/portraits/reference/mm/`); the `9pcNNbod`
   bodies from the catalogue.
6. If possible, a preview with equipment: `tools/mm9_import_discovery/render_paperdoll_equipment_preview.py
   --character-ids <row> --item-id … --extra-icon-root <folder> --extra-icon-scale 2` (as in the author's `dolls.py`:
   the new body under the donor body's name, the item pictures in the same folder). If this needs more than
   downloading pictures, skip it: equipment is checked in game.
7. **Check on Medusa** (`/home/plane/projects/openyamm-minotaur-v2.3/output/portrait-doll-project-medusa`):
   `portrait_kit.py qa portraits/med01/v2/final` gives FAIL 0 as before; `doll_graft.py extract` over `raw/g2.png` from
   `portraits/med01/doll-graft/pc04/` with its `graft.json` at skin strength 0.65 gives a body equal to
   `portraits/packages/medusa_pc04/doll/body.png` (difference ≤ 1 per channel; this pack was checked in game and built
   with the same algorithm as in `doll.en.md`). The doll on `pc02` was built before the dark-area growth: for it only
   report how many pixels differ from `medusa_portrait_doll_graft`.
8. Report to the user: what was done, what was checked, what did not work. Commit the tools when the user says so.

## 5. Order for a character

Start the session in `$PACKS` (`cd /home/plane/projects/portrait-packs && codex`): all writes go there, the brief and
tools are read from `$REPO`. One character, one session; a round of doll fixes is a new session.

### Stage A. Input and card

The user gives: a picture, a photo or several, and/or a description; a name; optionally the `id`, sex, race, doll
row (then stop 2 is skipped) and wishes about the costume.

Codex creates `$PACKS/<id>/` (`id` is 1–32 characters of `a-z 0-9 _`; the name ≤ 48 characters), copies the inputs
into `input/` and writes `card.yml`:

```yaml
id: medusa
name: Medusa
sex: female            # female | male: sets the reference frames and the doll type
race_look: human       # human | elf | dark elf | dwarf | goblin | vampire | minotaur | troll
source: picture        # photo | picture | description
age: about 25
look: …                # overall look
face: …
eyes: …
brows: …
nose: …
lips: …
skin: …                # in words and an approximate hex
hair: …                # colour, length relative to the jaw and shoulders, parting, fringe
marks: …               # asymmetric ones: the character's own side, "never mirrored"
head_accessories: none
negatives: []          # what the generator tends to add and must not
```

The card gives the CHARACTER LOCK (`faces.en.md`, section 3). Without a picture (a description only), prompt M has no
first attachment and no line about it.

### Stage B. Face master: **stop 1**

`faces.en.md`, section 4: four candidates → `face/candidates/masters.png`. Message to the user: the sheet, the card in
brief, what stands out in each candidate. The answer is a candidate number or remarks. After remarks: one change to
the card or the prompt, four new candidates (numbering continues); after two rounds without a choice, show everything
and wait for a decision.

### Stage C. The other 55 frames

`faces.en.md`, sections 5–7: turnarounds, expressions, poses, `qa` (FAIL 0), `face/review.md`. No stop. This is 70–90
generator calls; when the generator is overloaded, pause and retry, do not change the prompt.

### Stage D. Choosing the doll: **stop 2** (skipped if the row was already named)

From the [catalogue](dolls.en.md): rows of the same sex and doll type, of the character's race, **only with a
suitable donor face size** (section "Not every head fits every body": determine the character's hair class from the
master and record it in `card.yml` as `hair_volume: short | medium | full`); three recommendations by the catalogue's
rules with a reason; `doll_graft.py fetch-row` for them and `catalog-sheet` → `doll/catalog.png`: the bodies side by
side, captioned with the row and the costume in brief, and above the bodies their heads at one scale (the top of the
body ×2) and the master's head for comparison. Message:

```text
The face is ready: face/final/qa/sheet-game-size.png, animations face/final/qa/anim-*.gif.
N bodies suit the doll (<sex>, <race>). I recommend:
1. Row 4 (pc04): long dark hair, fair skin; green bodice and leggings, gloves. The graft was checked by the author.
2. …
3. …
All suitable ones: doll/catalog.png and the table below. What the row gives: the doll's race, pose and hands; class
and voice can be changed in party creation.
Answer with a row number; you can add "recolour the cloth to <colour>" or "no doll".
```

### Stage E. The doll

`doll.en.md`: `graft.json` for the donor → `prepare` (look at `seams.png`) → three candidates → `extract` → `qa` →
the choice of candidate and skin strength per section 5. Recolouring per section 7 if the user asked. No stop.

### Stage F. The pack

```sh
python3 $REPO/tools/make_portrait_package.py $PACKS/<id>/face/final --id <id> --name "<name>" \
  --base-character <row> --doll $PACKS/<id>/doll/package-doll \
  --output $PACKS/<id>/package/<id> --zip
```

`face/final` holds 944×1264 frames; the pack maker scales them down to 118×158 itself and removes the key colours.
`package-doll/` holds only `body.png`. Without a doll, no `--doll`.

Check the pack with a script: `portrait.yml` (id, name, base_character); 56 frames 118×158, PNG of bit depth 8 and
colour type 6 (RGBA); `doll/` holds only `body.png`, of the donor body's size; each file ≤ 1 MB; the zip is there.

The final message to the user: where the folder and zip are; how to import (**Add Portrait...** → the folder
`package/<id>`; a zip must be extracted first); what the base row gives; the sheets `doll/qa/heads-x4.png` and
`dolls-x2.png`; how to change the doll without generating (`doll_graft.py package g2 s100`: another candidate or skin
strength); a re-import of the same `id` shows after the game restarts; for a photo, a reminder about sharing.

## 6. Model and effort

The main Codex model (not mini), effort **high**: both for stage 0 and per character. Picture quality does not depend
on effort, a separate generator draws them; the model decides how closely the rules of section 3 are followed.

## 7. Skill

The brief can be packaged as a Codex skill (a skill folder with `SKILL.md`; Codex knows where to put it). `SKILL.md` is
sections 2, 3 and 5 of this file plus the header:

```yaml
---
name: openyamm-portrait-pack
description: Make an OpenYAMM custom portrait pack (56 face frames and a paperdoll body) from a picture, photo or
  description, for the in-game Add Portrait importer. Use when the user asks for a new party portrait or doll.
---
```

`faces`, `doll` and `dolls` are the skill's references (links to `$REPO/docs/portrait-pack/` or copies), the scripts
are `$REPO/tools/portrait_pack/`. Write the `$REPO` and `$PACKS` paths into the skill explicitly.

## 8. Done when

- Stage 0: tools in `tools/portrait_pack/`, the Medusa check passed.
- A character: `face` has `qa` FAIL 0 and `review.md`; `doll` has a chosen candidate without FAIL and `review.md`; the
  pack is built and checked by the script; the user got the final message. The in-game check is the user's.
