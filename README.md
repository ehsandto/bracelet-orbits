# BraceletOrbits

`count(coordinate, digest)` computes how many distinct closed-loop patterns a published design brief allows. Supply a commit-pinned GitHub text path and its SHA-256. Briefs describe three to twelve beads in up to four colors. They specify whether reversals count as equivalent and treat rotations as equivalent.

The leader and validators independently fetch the complete brief, verify its bytes, and ask an LLM to extract each color count and the reflection rule. Agreement requires identical full source text and normalized design fields. An unresolved brief yields `UNRESOLVED` without a count.

The contract uses Burnside's lemma. For each permitted transformation it counts fixed arrangements by assigning a single color to each cycle of positions. It divides the sum of those fixed counts by the number of transformations. The receipt includes the complete evidence and the fixed counts so readers can reproduce the calculation. A rotation at index `s` sends position `i` to `(i + s) mod n`. A reflection at index `s` sends it to `(s - i) mod n`.

Run `pip install -r requirements-dev.txt`, `genvm-lint check contracts/BraceletOrbits.py`, and `python -m pytest tests -q`.

[StudioNet verification](LIVE_PROOFS.md) · [Submission text](SUBMISSION.md)
