# PATCHES

Moki & Julio (AI-assisted) · release copies of the lab files

## In plain words

Every file under code/ is a copy of a file our computations, proofs and referee rounds produced. The copies were made
by one deterministic script, scrub.py, which changes only three things: absolute folder names of the working machine
become paths relative to the repository root, the call to the computer-algebra program Singular reads the environment
variable SINGULAR_CMD instead of a fixed launcher, and a few lab-internal role words become neutral ones. Nothing else
in any file was changed. Of the 193 copied files, 123 are byte-identical to the lab file.

This is a one-way change, not a reversible placeholder table, so tools/path_patch.json is empty. For every shipped file
HASHES.md lists the sha256 of the lab original (and, where one exists, the hash pinned in the seal ledger before the
run) next to the sha256 of the shipped copy. tools/pins.json carries both for the 49 pinned files:
`sha256` is checked against the shipped bytes by `python tools/check_pins.py`, and `pinned_original_sha256` is the
ledger pin of the lab original (rows quoted in LEDGER-EXCERPT.md).

## Redacted

Nothing is redacted. Three neutral-word replacements were passed to scrub.py on the command line and not stored (a
personal name in one referee note, an assistant product name in one referee header, an unfinished-work marker in
PROOF-SNAP.md); they are part of the scrubbed hashes in HASHES.md.

## Edited after scrubbing

One file under code/, theory/gap3-proof/PROOF-GAP3-v4.md (not pinned; the lab original is unchanged), was edited after
scrubbing in the final release referee round:

- Section 6: "dated 06:13 local = 10:13Z" became "dated 10:13Z" (removes the local time zone).
- Section 6.1: "Times: 15.6-23.6 s" became "Times: 13.0-23.6 s (six .prog records)", matching the shipped records.
- Section 8: "2x2: 4 solutions per cut" was dropped from the list of CERTIFIED counts (at d = 2 that count is a
  floating-point check and no record is shipped), and the status row "evidence d = 2, 3, 4" became
  "evidence d = 3, 4 (d = 2 float only)".

| file | original sha256 (lab) | scrubbed sha256 (scrub.py output) | shipped sha256 |
|---|---|---|---|
| code/theory/gap3-proof/PROOF-GAP3-v4.md | b7af39d15f1f2fb17cfa6473d4d585f9283121a70e299b813386ac5a2663471b | a1902c7db6727d6e770ea6348ec95e89d661235f5ca1661454d610cc0534dd9e | b70f1b4c84de0c318d973d416761136ae77a304ef4c5c3896de08ff378644aac |

Two earlier proof versions that v4 cites, theory/gap3-proof/PROOF-GAP3-v2.md and PROOF-GAP3-v3.md, were added in the
same round as plain scrub.py copies (no edit after scrubbing). PAPER.md and README.md were edited in the release
rounds (citations, rounding fixes, open doors, figures, the d = 2 row of the stray-count table, the Lean paragraph);
they are not pinned.
