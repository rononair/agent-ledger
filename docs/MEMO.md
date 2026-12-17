# Decision memo: how much autonomy should the purchase-approval agent get?

**To:** Finance operations lead  **From:** Rohan  **Status:** based on a simulation; see limits

## Recommendation
Do not give an AI agent blanket approval authority. Put a dollar limit on it, send everything above the limit (and anything the agent is unsure of) to a person, and benchmark the agent against a plain rules engine before paying for it.
In this simulation the strongest agent setup, with a limit of about $10,000, was worth **$7.73 per request** at the median (range $4.05 to $12.59), roughly **$387k a year at 50,000 requests**, against **$4.22** ($211k a year) for a rules engine alone.
Weaker agents lost to the rules engine, so the decision is not "AI or no AI" but "is this particular agent better than rules, measured on our cases".

## What I measured
Setups compared: a rules engine (real) and three simulated agents of increasing skill. Each request was routed to a human if it exceeded a dollar limit or the agent's confidence was low. Every outcome was priced. Limits were tuned on 1,500 cases and results reported on a separate 500-case holdout, with 600 Monte Carlo draws over cost assumptions.

| Setup | Accuracy | Best limit | Sent to a human | P15 | **P50** | P85 | Per year (P50, 50k requests) | Beats all-human |
|---|---|---|---|---|---|---|---|---|
| RULES (real rules) | 79.2% | $5,000 | 32% | $2.92 | **$4.22** | $5.72 | $211k | 100% |
| AGENT-S (simulated) | 91.0% | $250 | 66% | $0.83 | **$1.56** | $2.45 | $78k | 98% |
| AGENT-M (simulated) | 97.4% | $1,000 | 41% | $1.85 | **$3.61** | $5.37 | $180k | 97% |
| AGENT-L (simulated) | 99.6% | $10,000 | 0% | $4.05 | **$7.73** | $12.59 | $387k | 94% |

## Why not just maximise accuracy
Accuracy hides the tail. A single missed $10,000 duplicate wipes out the $6 review saving on more than 1,600 cheap approvals. That is why the limit is chosen by its 15th-percentile outcome, not its average.

## What could go wrong with this analysis (interview-ready)
1. **Synthetic data.** Nothing here proves a real model behaves this way. Fix: run `study/agents_real.py` on the same cases and compare.
2. **Simulated agents assume errors track difficulty.** Real failures cluster (injection attempts, odd vendors). Fix: add adversarial cases and measure them separately.
3. **Confidence may not be calibrated.** If a real agent is confidently wrong, the confidence floor protects nothing. Fix: plot confidence against accuracy on real runs.
4. **Cost inputs are assumptions** ($6 review, loss shares, $20 + 3% friction). They are varied, but a finance team should replace them with their own.
5. **Only one process and one kind of agent.** No chained agents, no humans adapting to the dial.

## Next steps
Run two or three real models on the same cases and replace the simulated profiles. Add a calibration chart. Replace cost assumptions with the company's. Then re-tune the limit.
