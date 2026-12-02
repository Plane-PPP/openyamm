[Русский](README.md) | **English**

# Material by the OpenYAMM author

Read-only copies (2026-11-18): in this checkout their folders are outside the sparse patterns, and some objects are
missing from the partial clone. Do not run them as they are: carry them over following the [brief](../README.en.md).

| File | Original (upstream `pjasicek/openyamm`) | What it holds |
|---|---|---|
| `mm9_pc_dolls-README.md` | `level_generation/ui/hud_inventory/mm9_pc_dolls/README.md` | the "new head on an existing body" method for 20 MM9 heroes; the donor's body and hands unchanged |
| `mm9_pc_dolls-dolls.py` | `…/mm9_pc_dolls/dolls.py` | `prepare` (donor crop ×4, identity strip, brief) and `extract` (registration by the body, skin tone transfer in Lab, difference mask, seam) |
| `mm9_pc_dolls-pc02-brief.md` | `…/mm9_pc_dolls/pc02/brief.md` | the Codex brief for the `pc02bod` body; the result is `9pc02bod` |
| `mm9_pc_dolls-pc02-codex_last_message.md` | `…/mm9_pc_dolls/pc02/codex_last_message.md` | Codex's answer: 1254×1254 RGBA, one corrective regeneration |
| `mm9_pc_portraits-PLAYBOOK.md` | `…/mm9_pc_portraits/PLAYBOOK.md` (GitHub, `master`) | lessons of generating portraits in Codex: do not trust the transparency self-check, no more than 5 input pictures, one regeneration, retry on overload, name asymmetric marks from the character's side |
| `hesper_paperdoll-CODEX_BRIEF.md` | `level_generation/ui/hesper_paperdoll/CODEX_BRIEF.md` | generation is only a proposal; the script sets the exact shape |

The seams of the author's grafts for every donor are in the [catalogue](../dolls.en.md), column "Seam".
