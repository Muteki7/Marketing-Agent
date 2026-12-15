# Final submission

The three files built on 2026-12-13 and emailed to HackerRank. The platform upload was missed, so they have no official score.

| File | Size (bytes) | SHA-256 | Where it is |
| --- | ---: | --- | --- |
| `output.csv` | 2,195,767 | `f042c2028d1e9ec67f0452cb5ece1d0d0f76715117da1a712739d022d3a7532a` | This folder |
| `code.zip` | 3,890,277 | `b580cd78157c364968cff8ff7312a190a605d20663c13079f333cf9f276d3845` | Kept privately in the local archive |
| `chat_transcript.zip` | 3,567,094 | `843e4d7b2a3eb86da86c5a20c2ef44d90927a07afbe5b8b2de1ea4e79de86010` | Kept privately in the local archive |

- **`output.csv`** holds the 500 campaign plans. It is never edited or regenerated here.
- **`code.zip`** holds the solution, its reports and the traces of the scored run. The code that produced `output.csv` is in this repository at tag `E12-ready`.
- **`chat_transcript.zip`** holds the development log and the coding-agent session traces.

The two zips were removed from this repository's history on 2026-12-15. Their hashes are listed so that a private copy can be checked against what was sent.

## Check `output.csv`

Git on Windows may convert line endings in the checked-out file, which changes its hash. Check the committed copy instead, from Git Bash:

```bash
git show HEAD:Final_submission/output.csv | sha256sum
```
