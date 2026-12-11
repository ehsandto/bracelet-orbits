# BraceletOrbits — Exact Symmetry Counts from Published Design Briefs

**Contribution type**

Builder → Intelligent Contracts

BraceletOrbits counts distinct closed-loop bead arrangements described in a prose design brief. The leader and validators independently fetch the full commit-pinned text, check its SHA-256, and use an LLM to extract the exact color counts and reflection rule. Validators compare the complete evidence and all normalized fields. The reflection decision changes which arrangements the contract treats as equivalent.

The contract uses Burnside's lemma to count distinct patterns. Each receipt includes the source, extracted design, and number of arrangements fixed by each permitted rotation or reflection. The fictional demonstration uses two beads of each of three colors.
