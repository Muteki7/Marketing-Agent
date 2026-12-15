# Commit map: old to new

The history was rewritten twice on 2026-12-15. The first rewrite made this repository start from one commit importing the organizers' starter kit, which changed every hash. Documents written before then (`schema_map/eval_plan.md`, the experiment summaries, the development log) cite the **old** hashes. Use this table to find the matching commit here.

| Old | Here | Subject | Tag |
| --- | --- | --- | --- |
| 44cc3a7 (upstream) | ea04c34 | Import of the starter kit | |
| 214ee90 | 714fe93 | Schema mapping | |
| 376211c | 0cc5679 | T0 smoke tests passed | |
| a92b213 | 21d90c7 | Eval harness built, vision model calls cached | |
| 9e72ecb | 16dd0b4 | Code-computed allocation, metric tolerance 0.0 | |
| 037f099 | 92471b9 | Fallback row carries code allocation, metrics and citations | |
| 58bf6e2 | 4970496 | E3 fixes applied, E4 run | |
| d69dd3f | 8cebe44 | Baseline, E4 with two judge fixes | `E4-baseline` |
| 2f7520e | c92e13e | E5 results: failed on a shared SQLite connection | |
| 176a825 | 1c7351c | E5 fixes | `E5-fixes` |
| f37f6a5 | 71f962a | E5 rerun passes | `E5-probe` |
| 7427a6c | 4c45b9e | `fits_deadline` rationale rule, plan for the remaining run | `E7-ready` |
| 2da19d6 | 4f3c5f6 | E7 results: media descriptions not adopted | `E7-media-not-adopted` |
| 866a601 | b7125c5 | E9 cleared, range check fixed, bare arm IDs | `E9-api-parity` |
| 12cba0d | 227e22d | Held-out rule, bare arm IDs | `E10-ready` |
| 805e6d9 | 31f6955 | E10 fixes: the code that produced the submitted `output.csv` | `E12-ready` |
| 915dfd7 | 33557bd | Final submission | `submission-final` |
| bb461db | 97a8421 | Git-ignore zip files | |

## The second rewrite

It removed `Final_submission/code.zip` and `Final_submission/chat_transcript.zip` from the history. Only the commit that added them and the commits after it got new hashes. Everything up to 31f6955 is unchanged. The hashes in the first column appear only in notes written between the two rewrites.

| Between rewrites | Here | Subject |
| --- | --- | --- |
| c4908ea | 33557bd | Final submission |
| d7a031a | 97a8421 | Git-ignore zip files |
| b902b12 | 01e0879 | Git-ignore hand-off notes |
| a43e55f | 2672e6d | Project README, charts, commit map |
| c8d4021 | f922500 | README typo fix |

## Tags

The tag column gives the names those documents use. If a tag is missing from your clone, use the commit in the second column.
