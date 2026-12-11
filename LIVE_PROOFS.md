# StudioNet verification

The deployed source matched GitHub. The deployment and both count transactions finalized with validator majority agreement. Each receipt returned the exact pinned text, two beads of each color, and the reflection rule stated in that brief.

| Operation | Receipt | Agree votes |
| --- | --- | ---: |
| Deployment | [StudioNet transaction](https://explorer-studio.genlayer.com/transactions/0x102b219bd5b214aa789368d53631127a6b04068cdefca689a66c04e3f60de3af) | 3 |
| Reversible brief | [StudioNet transaction](https://explorer-studio.genlayer.com/transactions/0x8a205f8e62c87937ec523e34eb5a34d606ee22ef49cd50e7a8cfc37e28fd17cf) | 3 |
| Oriented brief | [StudioNet transaction](https://explorer-studio.genlayer.com/transactions/0xe57754636f48b36f8e148075eb4d5d28ae011fbd2b6924c97c73660307ff4abb) | 3 |

| Equivalence rule | Sum of fixed arrangements | Symmetries | Distinct patterns |
| --- | ---: | ---: | ---: |
| Rotations and reflections | 132 | 12 | 11 |
| Rotations only | 96 | 6 | 16 |

Run `npm ci` and `node scripts/live.mjs --verify-only` to verify the receipts, source match, and fixed arrangement counts.

- [Deployed contract](https://explorer-studio.genlayer.com/address/0x16bd22A23a1025866710971bA070533877E2c61C)
- [Exact deployed source](https://github.com/ehsandto/bracelet-orbits/blob/63f2b6c501f32627e3f1dcbed2b617c6dd9b796d/contracts/BraceletOrbits.py)
- [Complete evidence and receipts](PROOFS.json)
