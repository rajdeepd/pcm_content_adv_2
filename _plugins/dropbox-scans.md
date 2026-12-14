# Dropbox scan map

S3 host: `https://pcm-content-adv-2.s3.us-east-1.amazonaws.com` (bucket in account 844560741562; the old `pcm-content-adv` account is suspended)

Dropbox root: `~/Dropbox/Dropbox/modulus 2026`

Page files are `page-001.png`, `page-002.png`, and so on. Backup folders (`- original backup`, `- originals`) are not the live source.

The local server maps an S3 prefix to a Dropbox folder. On this machine the image is read from that folder when S3 does not load. Nothing is copied into the site.

| Book | S3 prefix | Dropbox folder | Pages | Local key |
|---|---|---|---|---|
| Chemistry phase 2 phase-book | `class11/modulus/chemistry/phase2/phasebook/scans/` | `phase2/chem phase2 book/` | 172 | `chem-ph2-book` |
| Chemistry phase 3 phase-book | `class11/chem/phase3/phase-book/` | `phase3/chem phase 3 book/` | 282 | `chem-ph3-book` |
| Physics phase 3 phase-book (previous 50-page upload; not what Book scans serves) | `class11/physics/phase3/phase-book/` | `phase3/physics phase 3 phasebook/` | 50 | `phy-ph3-book` |
| Physics phase 3 phase-book, complete cleaned — live Book scans | `class11/physics/phase3/phase-book-2/` | `phase3/phase 3 physics phase book complete/cleaned/` | 218 | `phy-ph3-book-2` |
| Maths phase 3 phase-book | `class11/modulus/maths/phase3/scans/` | `phase3/maths-phase3-book/` | 222 | `math-ph3-book` |
| Physics phase 3 exercise book | `class11/physics/phase3/exercise-book/` | `phase3/phase 3 physics exercise book/` | 364 | `phy-ph3-ex` |
| Maths phase 3 exercise book | `class11/maths/phase3/exercise-book/` | `phase3/maths phase 3 exercise book/` | 165 | `math-ph3-ex` |
| Chemistry Phase 3 & 4 exercise book | `class11/chem/phase3-4/exercise-book/` | `phase3/chem phase 3 and 4 exercise book/` | 150 | `chem-ph34-ex` |
| Maths phase 4 phase-book | `class11/maths/phase4/phase-book/` | `phase4/maths-phase4-book/` | 237 | `math-ph4-book` |

Example: chemistry phase 3 phase-book scan 7.

- S3: `class11/chem/phase3/phase-book/page-007.png`
- Dropbox: `phase3/chem phase 3 book/page-007.png`
- Local URL: `/pcm_content_adv_2/local-scans/chem-ph3-book/page-007.png`

## File names that differ from the site URL

The site URL always uses `page-NNN.png`. The local server reads `__Page_NNN.png` when `page-NNN.png` is not in the folder.

- Chemistry phase 2: scans 1–70 are `page-NNN.png` (scan 70 is also stored as `__Page_070.png`; the server uses `page-070.png`). Scans 71–172 are `__Page_NNN.png`.
- Chemistry Phase 3 & 4 exercise book: scans 1–82 are `page-NNN.png`. Scans 83–150 are `__Page_NNN.png`.

## Not in Dropbox as page images

Chemistry Phase 4 phase-book and s-Block scans are on S3 only. The shared Phase 3 & 4 chemistry exercise book is the row above.
