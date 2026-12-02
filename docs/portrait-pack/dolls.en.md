[Русский](dolls.md) | **English**

# Doll catalogue: base characters for a pack

Reference to the [brief](README.en.md), stage D. Codex shows the user the rows of this catalogue filtered by the
character's sex and race, with three recommendations and a sheet of body pictures.

Source: `assets_dev/engine/data_tables/character_data.txt`, the rows with `Available at start` = `x` (only those are
offered in party creation; a portrait is offered wherever its base row is). Rows 9001–9024 (MM9 heroes) are the same
donor bodies with MM9 heads and are not needed as a base. Body pictures: `assets_dev/engine/icons_x2/<body>.png`. In a
partial clone they are usually missing; stage 0 puts the needed ones into `$PACKS/_cache/dolls/` (see README,
section 4).

## What the chosen row (`base_character`) sets

| What | From | Can it change |
|---|---|---|
| Doll type, pose, equipment placement | the row | no: every equipment picture depends on the type |
| Body and **hands** (with the hands' skin colour) | the row; the pack replaces only `body.png` | the hands are not recoloured: the character's skin must be close to the donor's |
| Race (racial skills) | the row | no |
| Default class and voice | the row | yes, in party creation |
| Where the portrait is offered | the row's race, classes and world | the game drops rows of a world whose data is not installed |

## Not every head fits every body

The graft keeps **the donor's face size**: that is intended, otherwise helmets would not sit on the head. The head
must not be scaled in the assembly. So two factors decide how large the character's head looks on the doll:

- **the donor's face** relative to the shoulders: it differs noticeably between bodies (the table below);
- **the character's hair volume**: full hair or a big beard adds up to a quarter of the width, a short haircut adds
  nothing.

Example (2026-11-19): David with a short haircut on `pc07` (a small face) looked small-headed in game next to `pc01`,
although the graft repeated the size of `pc07`'s head exactly. `pc01` itself looks large-headed only because of its
curls and beard.

The donor's face size is the width of the face skin to the width of the shoulders, measured on the catalogue's bodies
and checked by eye:

| Class | Men, type 0 | Women, type 1 |
|---|---|---|
| **large** | `mlfbod` 48, `mlcbod` 42, `mlhbod` 44, `mlbbod` 40, `pc35bod` 36, `mlgbod` 49 | `grlabod` 39, `grldbod` 45, `pc31bod` 32, `pc32bod` 34 |
| **medium** | `mlebod` 47, `7pc02bod` 52, `7pc01bod` 50, `pc33bod` 33, `mldbod` 46, `mlabod` 38, `7pc04bod` 54 | `pc06bod` 6, `pc36bod` 37, `pc08bod` 8, `pc02bod` 2 |
| **small** | `pc07bod` 7, `pc03bod` 3, `pc09bod` 9, `pc11bod` 11, `pc34bod` 35, `pc05bod` 5, `pc01bod` 1 | `7pc07bod` 53, `pc20bod` 20, `pc12bod` 12, `grlbbod` 41, `pc18bod` 18, `7pc05bod` 51, `pc04bod` 4, `grlcbod` 43, `7pc08bod` 55, `7pc20bod` 59 |
| not measured (skin not of a human colour) | vampires 13, 15; dark elves 17, 19; goblins 56, 58 | vampires 14, 16; `pc10bod` 10; goblin 57: judge by eye on the sheet of heads |

The number is the `character_data.txt` row. Dwarves (type 4): all four bodies have faces of one size.

Which bodies to offer, by the character's hair on the master `face/final/01.png`:

| The character's hair and beard | Offer | Do not offer |
|---|---|---|
| short, close-cropped, no beard | only **large** | medium and small: the head will be too small |
| medium (to the ears and jaw) or a small beard | large, medium | small |
| full, long or a big beard | any | — |

Bodies that do not fit go neither into the recommendations nor into the full list of stop 2. If the user names such a
body, warn in one sentence and do as they say.

## How to recommend (in order of importance)

0. The donor's face size from the table above: a filter, not a wish.
1. Sex and doll type, as the character's.
2. Race: an ordinary human gets human bodies; an elf, dark elf, dwarf, goblin or vampire gets a body of that race
   (ears, height, skin). Minotaurs and trolls only for characters of those races. Dragons do not fit (see below).
3. The skin of the body and hands is close to the character's: the hands stay the donor's.
4. The donor's hair length is close to the character's: the new hair takes the place of the old. A donor with long
   hair for a short-haired character: Codex paints the shoulders in; it works, but worse.
5. There is an author's seam ("Seam" column): a graft onto this body was already checked by the OpenYAMM author.
6. The costume is up to the user. Only the cloth colour can change without generating (`doll.en.md`, section 7).

"Seam" is the body row below which the body stays the donor's byte for byte, measured from the author's grafts
(`9pcNNbod` against the donor, a 24 px band). "—" means the seam is found on the `seams.png` sheet (`doll.en.md`,
section 2).

## Women, type 1 (body 166×594 unless noted)

| Row | Body | Race | World | Head: hair, skin | Costume | Seam |
|---|---|---|---|---|---|---|
| 2 | `pc02bod` | human | mm8 | long chestnut, fair skin | blue-grey bodice and leggings, leather trim, tall brown boots | 122 (Medusa: checked in game) |
| 4 | `pc04bod` | human | mm8 | long dark chestnut, choker, fair | green bodice and leggings, leather gloves and leg wraps | 150 |
| 6 | `pc06bod` | human | mm8 | long light brown, fair | lilac laced top, white leggings with orange stripes, dark boots | — |
| 8 | `pc08bod` | human | mm8 | pulled back, circlet with a stone, fair | green laced top, mint trousers, dark blue boots | — |
| 10 | `pc10bod` (166×580) | human | mm8 | long black, very pale | white-grey bodysuit with a black spider, black boots | — |
| 12 | `pc12bod` | human | mm8 | short black, dark-skinned | translucent beige bodysuit with a spider, dark boots | — |
| 37 | `pc36bod` | human | mm8 | long auburn, fair | black leather bodysuit with a deep neckline, side lacing, barefoot | — |
| 39 | `grlabod` | human | mm6 | blond, circlet | red laced corset, red leggings, brown boots | — |
| 41 | `grlbbod` | human | mm6 | black, headband, dark-skinned | brown leather bodice and leggings, an armlet | — |
| 43 | `grlcbod` | human | mm6 | dark red | blue shirt, blue trousers, blue belt, brown boots | — |
| 45 | `grldbod` | human | mm6 | blond braids, diadem | green top and trousers, gold belt, brown boots | — |
| 51 | `7pc05bod` | human | mm7 | long red, fair | black leather bodysuit with a belt, sandals (the same for 51, 53, 55) | — |
| 53 | `7pc07bod` | human | mm7 | long black, East Asian look | the same black bodysuit | — |
| 55 | `7pc08bod` | human | mm7 | dark, dark skin | the same black bodysuit | 120 |
| 14 | `pc14bod` | vampire | mm8 | short reddish, white-blue skin | black and white "cracked" bodysuit with a red mark | — |
| 16 | `pc16bod` | vampire | mm8 | long black, pale | red and white "cracked" bodysuit, an ankh | — |
| 18 | `pc18bod` | dark elf | mm8 | dark, red-brown skin | black top and briefs, leg wraps | 105 |
| 20 | `pc20bod` | dark elf | mm8 | curly black, red skin | green top and briefs | — |
| 32 | `pc31bod` | elf | mm8 | silver braids, pointed ears | laced leather vest, blue trousers, barefoot | 135 |
| 34 | `pc32bod` | elf | mm8 | auburn, pointed ears | laced leather vest, green trousers, barefoot | 135 |
| 57 | `7pc19bod` | goblin | mm7 | dark, green skin | white and green outfit | — |
| 59 | `7pc20bod` | goblin | mm7 | dark, green skin | white and red outfit | — |

## Men, type 0 (body 272×638 unless noted)

| Row | Body | Race | World | Head: hair, skin | Costume | Seam |
|---|---|---|---|---|---|---|
| 1 | `pc01bod` (262×648) | human | mm8 | chestnut curls, beard | bare torso, orange scaled leggings, green briefs | — |
| 3 | `pc03bod` (262×650) | human | mm8 | dark, headband | bare torso, blue briefs with a belt, red studded leggings | 100 |
| 5 | `pc05bod` | human | mm8 | short dark | purple-grey open vest, green tights | 96 |
| 7 | `pc07bod` | human | mm8 | short light brown | grey leather vest, dark red tights | 92 |
| 9 | `pc09bod` | human | mm8 | ponytail, dark-skinned | blue-black tunic, dark scaled tights | — |
| 11 | `pc11bod` (262×636) | human | mm8 | almost bald | black bodysuit, yellow tunic with a high collar | — |
| 36 | `pc35bod` (262×650) | human | mm8 | slicked-back dark, moustache | bare torso, orange scaled leggings, green belt | — |
| 38 | `mlabod` | human | mm6 | beard, headband with a stone | green tunic and trousers | — |
| 40 | `mlbbod` (262×650) | human | mm6 | eyepatch | open sleeveless mail vest, dark trousers | — |
| 42 | `mlcbod` | human | mm6 | short dark | striped white and brown doublet, brown trousers | — |
| 44 | `mlhbod` | human | mm6 | light brown | turquoise tunic with a baldric, green trousers | — |
| 46 | `mldbod` | human | mm6 | long red, moustache | black and grey laced doublet, black trousers | — |
| 47 | `mlebod` | human | mm6 | long black | cream shirt with a red pattern, dark red trousers | — |
| 48 | `mlfbod` | human | mm6 | dark | blue tunic with a jabot, blue trousers, white stockings | — |
| 49 | `mlgbod` | human | mm6 | slicked-back dark | brown leather tunic, ochre trousers | — |
| 50 | `7pc01bod` | human | mm7 | short, beard | black leather suit with straps, barefoot (the same for 50, 52, 54) | — |
| 52 | `7pc02bod` | human | mm7 | moustache | the same black suit | — |
| 54 | `7pc04bod` | human | mm7 | beard, dark skin | the same black suit | 100 |
| 13 | `pc13bod` (262×646) | vampire | mm8 | pale skin, pointed ears | bare torso, a skull pendant, red and white trousers | — |
| 15 | `pc15bod` (260×640) | vampire | mm8 | bald, pale | an eye amulet, red suit | — |
| 17 | `pc17bod` (260×640) | dark elf | mm8 | white hair and moustache, dark red skin | olive-gold tunic and trousers | — |
| 19 | `pc19bod` (260×640) | dark elf | mm8 | bald, red skin | dark tunic, grey-lilac trousers | — |
| 33 | `pc33bod` | elf | mm8 | dark, pointed ears | laced leather vest, green tights, barefoot | 98 |
| 35 | `pc34bod` | elf | mm8 | black, pointed ears | leather vest, brown-red tights, barefoot | 98 |
| 56 | `7pc17bod` | goblin | mm7 | ponytail, green skin | lilac tunic with a fur collar, brown trousers | — |
| 58 | `7pc18bod` | goblin | mm7 | green skin | red tunic with fur, green trousers | — |

## Dwarves, type 4 (body 226×654; the head is lower: it starts at about y 55–65)

| Row | Body | Sex | Head | Costume | Seam |
|---|---|---|---|---|---|
| 62 | `7pc13bod` | m | long black beard | red shirt, fur vest, beige trousers | 195 |
| 63 | `7pc14bod` | m | grey hair and beard | mint shirt, brown vest | 165 |
| 64 | `7pc15bod` | f | blond braids | red corset, white sleeves, green trousers, sandals | 145 |
| 65 | `7pc16bod` | f | red braids | purple corset, white sleeves, brown trousers | 180 |

## Only for their own race

| Rows | Bodies | Why |
|---|---|---|
| 21, 22 | `pc21bod`, `pc22bod`: minotaurs, type 2 (≈195×620) | a bull's head and hooves: only for a minotaur character |
| 23, 24 | `pc23bod` (226×654), `pc24bod` (230×638): trolls, type 3 | a troll's head and skin |
| 25, 26, 72, 75 | dragons, type 5 (350×756) | the picture is a dragon against a landscape, without a separate head and without equipment: a head graft does not work. Do not offer |

## Where the donor's head is (for `head_box`)

From the author's grafts: women 166×594, head and hair at x 3–150, top at y 0–6; men 272×638, x 83–215, top at y 0–7;
dwarves 226×654, x 10–198, top at y 53–65. Leave a 10–20 px margin around the head box, but do not go past the canvas.
