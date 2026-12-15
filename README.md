# Marketing budget agent

An agent that decides where a marketing agency should spend its clients' remaining ad budgets. For each of 500 requests it picks which ads to fund, in which placements, and how much to spend. It cites the reports behind each decision and says what it left unspent and why. It reads eight SQLite databases and the campaign briefs, and comes with its own evaluator. Built for HackerRank Orchestrate, December 2026.

**Status:** the solution and the full 500-case run were finished on 2026-12-13, but I missed the platform upload. There is **no official score**. The files as emailed to HackerRank are frozen in [Final_submission/](Final_submission/).

| | |
| --- | --- |
| Allocations matching the worked samples | **37 of 37**, exact to the dollar |
| Metric values matching the worked samples | **476 of 476** |
| Scored rows that pass the agent's own checks | 498 of 500 (consistency, not accuracy) |
| LLM judge on the written text, 52 cases | 25 pass, 15 weak, **12 fail** |
| Scored rows known to overspend a cap stated in the request | **9** ([details](#known-limitations)) |
| Estimated cost of the full run, judge included | $1.42 |

## The idea: the model interprets, code computes

Language models read briefs well and do budget arithmetic unreliably. So code does everything that can be computed: eligibility, metrics, the allocation and the core citations. The model (Claude Haiku 5.5) does two jobs: it reads the request, and it writes the explanation. Code checks both before anything is written to the output.

```mermaid
flowchart TD
    REQ["Request<br/>question, budget, cutoff date"] --> S1
    DB[("SQLite reports<br/>and campaign briefs")] --> S1
    S1["<b>S1 · Case file</b> (code)<br/>only records reported by the cutoff date"] --> S2
    S2["<b>S2 · Interpret</b> (model)<br/>what is asked, stated values, hard stops"] --> G2
    G2{{"<b>Gate G2</b> (code)<br/>is every quote exact?"}}
    G2 -- "no: ask once more" --> S2
    G2 -- "yes" --> AL
    AL["<b>Allocate</b> (code)<br/>rank by value per dollar, fill to the caps"] --> S3
    S3["<b>S3 · Write the plan</b> (model)<br/>comparisons, creative ideas, rationale"] --> G3
    TOOLS["Read-only lookup tools"] <--> S3
    G3{{"<b>Gate G3</b> (code)<br/>nine policy checks"}}
    G3 -- "rejected once: retry" --> S3
    G3 -- "rejected twice" --> RP["Repair (code)"]
    RP -- "still invalid" --> FB["Code-only fallback row"]
    G3 -- "accepted" --> S4
    RP -- "valid" --> S4
    FB --> S4
    S4["<b>S4 · Write one CSV row</b> (code)"]
```

- **Allocation rule.** An ad in a placement can be funded only if its primary result is confirmed, its secondary metric is confirmed and within the client's limit, and the placement is open. Those that qualify are ranked by value per dollar of past spend, then each is funded up to the smallest of the budget left, the ad's own limit and the room left in the placement. When a booking can't be split, code tries every funding order and keeps the best projected total.
- **Gate G2.** Every quote the model extracts must be an exact substring of its source, and every number must appear in its quote.
- **Gate G3.** Checks eligibility, caps, arithmetic, exact metric values, citations visible at the cutoff date, well-formed comparisons, and that the plan's allocation equals the one code computed.
- **Refusals.** A case that Haiku refuses is re-run from scratch on Sonnet 5.5. No larger model is used.

The step-by-step version is in [code/README.md](code/README.md), and the design decisions are in [schema_map/build_approach.md](schema_map/build_approach.md).

## Results

### Against known answers

The organizers supplied 37 worked samples. They are the only labelled data, so they are the closest thing here to an accuracy test.

- The allocation rule reproduces **37 of 37** allocations exactly ([E1](code/eval/results/E1_20261213-1026/summary.md)).
- Computed metrics match **476 of 476** reference values ([E2](code/eval/results/E2_20261213-1027/summary.md)).

These samples also shaped the design. I tuned on 25 of them. The other 12 were held out, used to confirm the allocation rule in E1, then run once through the full agent in E10. Fixes followed from that run, so they are no longer unseen data.

### On the 500 scored requests

There is no answer key for these, so the chart shows two weaker measures.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/verdicts-dark.svg">
  <img alt="Gate verdicts on all 500 rows: 498 pass, 0 pass with repair, 1 code-only fallback, 1 fail. LLM judge on 52 cases: 25 pass, 15 weak, 12 fail." src="docs/img/verdicts-light.svg">
</picture>

- **498 of 500 is not accuracy.** It means each row passes the agent's own rules. Constraints the rules don't cover go unnoticed, and [we know of some](#known-limitations).
- **The written reasoning is the weakest part.** The judge failed 12 of the 52 cases it read, and 10 of those 12 had passed the gate. The slice is 50 random cases plus the 2 fallbacks. The judge is also Haiku 5.5, so treat its scores as a signal, not a verdict.
- **Both fallbacks came from API rate limits** (HTTP 429), not from bad plans. One is also the single fail: its request asks for a test, and a fallback row can't propose one.

Per-case verdicts are in [evaluation/evaluation.md](evaluation/evaluation.md).

### Across experiments

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/experiments-dark.svg">
  <img alt="Experiment metrics by case set. dev10: evidence recall 0.56 in E3, 0.91 in E4, 0.94 in E7; judge reasoning 3.66 in E4 and 3.80 in E7. holdout12, E10: evidence recall 0.82, comparisons agree 0.83, judge reasoning 3.25." src="docs/img/experiments-light.svg">
</picture>

*Evidence recall* is the share of the reference plan's citations that the agent also cites. *Comparisons agree* scores A/B tests against the reference. Judge scores run from 1 to 5. Allocation scores are left out because they are perfect by construction.

### Cost

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/cost-dark.svg">
  <img alt="Tokens: 38% uncached input, 47% cached input, 15% output. Cost: 33% uncached input, 4% cached input, 63% output." src="docs/img/cost-light.svg">
</picture>

The 500 plans took 1,324 model calls and an estimated $1.34, plus $0.08 for the judge. These are token counts times list prices, not invoices ([usage report](evaluation/usage_report.md)). Describing the images and videos was a separate one-time cost of about $0.10. Those descriptions are used only by the judge.

## Experiments

Pass rules were written before each run. Where a rule later looked wrong, the original result stands and the summary explains why.

| ID | Question | Cases | Result |
| --- | --- | --- | --- |
| [E1](code/eval/results/E1_20261213-1026/summary.md) | Can a simple rule reproduce the allocations? | 37 samples | Yes, 37/37. Allocation moved from the model into code |
| [E2](code/eval/results/E2_20261213-1027/summary.md) | How exact must metric values be? | 37 samples | Exact after rounding to 2 decimals, half to even |
| [E3](code/eval/results/E3_20261213-1342/summary.md) | Does the full chain work? | dev10 | Pass, but evidence recall was only 0.56. Code now adds the core citations |
| [E4](code/eval/results/E4_20261213-1511/summary.md) | What is the baseline, and how noisy is it? | dev10 × 3 | Recall 0.91. The spread between repeats is the bar for later changes |
| [E5](code/eval/results/E5_20261213-1548/summary.md) | Do rules the samples never exercise hold? | probe8 | **Fail.** Threads shared one database connection, which silently corrupted case files |
| [E5 rerun](code/eval/results/E5_20261213-1608/summary.md) | Same, after the fixes | probe8 | Pass |
| [E7](code/eval/results/E7_20261213-1628/summary.md) | Do image and video descriptions improve plans? | dev10 | Rule not met, so not adopted |
| [E9](code/eval/results/E9_20261213-1649/summary.md) | Does the API match the CLI used in development? | api3 | Pass, after fixing a rounding bug in the check itself |
| [E10](code/eval/results/E10_20261213-1707/summary.md) | Does quality hold on held-out cases? | holdout12 | **Rule failed.** The recall drop was traced to case mix; unrequested tests in 2 cases were fixed before E12 |
| E12 | Full scored run | 500 | See [Results](#results) |

E6, E8 and E11 were skipped to save budget. Case sets, rules and decisions are in [schema_map/eval_plan.md](schema_map/eval_plan.md).

## Known limitations

- **Constraints stated only in the question can be missed.** Of the 500 requests, 18 set a shared cap across two ads in the question text. The allocator has no field for it, so **9 of those 18 rows overspend the cap, by $15 each**, and the gate still marks them as passing. `python docs/check_shared_caps.py` lists them.
- **Creative requirements are only partly enforced.** Some ad limits say what the image or copy must show. The agent excludes an ad on those grounds only if the model flags the text as a hard stop. A loose keyword scan finds 52 scored cases where this could matter.
- **Written reasoning is uneven,** as the judge results show. A common miss is a sub-question in the request that never gets answered.
- **Text varies between runs.** Given the same interpretation of the request, the allocation and metrics don't change. The model's reading of hard stops can occasionally change which ads qualify.

**Next steps**

1. Have the model extract shared caps and exclusions as typed, quote-checked constraints that the allocator must obey, and add them to the gate.
2. Compute the answers to common sub-questions in code and pass them to the model.
3. Use a stronger judge, calibrated on the 37 samples first. Add checks that need no answer key, such as "halving the budget never raises spend", and a small hand-labelled set.

## Run it

You need Python 3.10 or later. Run everything from the repository root.

```bash
pip install -r code/requirements.txt
```

**Free, with no API key:**

```bash
python -m unittest discover -s code/tests -t code/tests             # 131 tests
python code/eval/offline/allocation_rules.py --cases samples        # the 37/37 result
python code/eval/offline/tolerance.py                               # the 476/476 result
python docs/check_shared_caps.py                                    # the 9 known overspends
```

**The full run (about $1.34 of API credit).** Copy `.env.example` to `.env` and set `ANTHROPIC_API_KEY`, then:

```bash
python code/run.py --set scored                    # writes output.csv and evaluation/usage_report.md
python code/eval/verdicts.py --run <run_id>        # writes evaluation/evaluation.md
```

These commands overwrite the two committed reports in `evaluation/`. To try a few requests first, use `python code/run.py --cases case_36,case_37`.

To redraw the charts from the saved results, run `pip install matplotlib`, then `python docs/make_charts.py`.

## Repository layout

| Path | Contents |
| --- | --- |
| [code/](code/) | The agent, its prompts and tests. Start with [code/README.md](code/README.md) |
| [code/eval/](code/eval/) | Scorer, LLM judge, verdicts, and [results](code/eval/results/) for every experiment |
| [evaluation/](evaluation/) | Verdicts and token report for the full run |
| [schema_map/](schema_map/) | How the data connects ([plain-English guide](schema_map/guide.md)), the design, and the evaluation plan |
| [docs/](docs/) | Chart and check scripts, and the [commit map](docs/sha-map.md) for older references |
| [Final_submission/](Final_submission/) | The frozen files. The 500 run traces are inside `code.zip` |
| [dataset/](dataset/), [problem_statement.md](problem_statement.md), [AGENTS.md](AGENTS.md), [SUBMISSION.md](SUBMISSION.md) | Supplied by the organizers |

<details>
<summary>SHA-256 of the frozen files</summary>

```text
f042c2028d1e9ec67f0452cb5ece1d0d0f76715117da1a712739d022d3a7532a  output.csv
b580cd78157c364968cff8ff7312a190a605d20663c13079f333cf9f276d3845  code.zip
843e4d7b2a3eb86da86c5a20c2ef44d90927a07afbe5b8b2de1ea4e79de86010  chat_transcript.zip
```

Git on Windows may convert line endings in the checked-out `output.csv`, which changes its hash. Check the committed copy instead, from Git Bash: `git show HEAD:Final_submission/output.csv | sha256sum`.

</details>

## Credits

The problem statement, dataset, campaign briefs and starter files are from HackerRank Orchestrate, December 2026 ([upstream repository](https://github.com/interviewstreet/hackerrank-orchestrate-december26)), and remain the property of their owners. The performance figures in the dataset are synthetic. The agent, evaluator and analysis were built with Claude Code.
