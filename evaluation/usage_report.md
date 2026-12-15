# Token usage and cost: run `E12-full`

- Provider: Anthropic (Claude API, `anthropic` Python SDK). Backend: api.

## Generation (S2 interpret + S3 plan)

- Requests: 500
- Model calls: 1324

| Model | Calls | Input | Output | Cache write | Cache read | Total tokens | Est. cost (USD) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| claude-haiku-5-5 | 1324 | 4,383,420 | 1,702,589 | 0 | 5,416,732 | 11,502,741 | 1.3438 |
| **All models** | 1324 | 4,383,420 | 1,702,589 | 0 | 5,416,732 | 11,502,741 | 1.3438 |

- Total tokens: 11,502,741; average per request: 23,005
- Estimated total cost: $1.3438; per request: $0.0027

## Evaluation judge (T2 slice, reported separately)

- Requests: 52
- Model calls: 59

| Model | Calls | Input | Output | Cache write | Cache read | Total tokens | Est. cost (USD) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| claude-haiku-5-5 | 59 | 378,819 | 73,625 | 1,348 | 78,184 | 531,976 | 0.0756 |
| **All models** | 59 | 378,819 | 73,625 | 1,348 | 78,184 | 531,976 | 0.0756 |

- Total tokens: 531,976; average per request: 10,230
- Estimated total cost: $0.0756; per request: $0.0015

## Overall

- Estimated cost, generation + judge: $1.4194

Prices (USD per million tokens): claude-haiku-5-5: in 0.1, out 0.5, cache read 0.01, cache write 0.125.
Costs are estimates from token counts and list prices, not invoices.
