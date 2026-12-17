# Agent Ledger

**How much autonomy should an AI agent get on a business process, in dollars?**

A decision-analytics study of an AI agent approving purchase requests, plus a physical demo: a
talking pet on a GitHub Universe 2026 badge (Raspberry Pi RP2350, MicroPython) where *you* set the
agent's dollar limit with a dial, and act as the human in the loop for everything above it.

![Agent Ledger on the badge simulator](docs/screens.png)

## The finding

I priced every outcome (agent cost, human review, missed bad purchases, wrongly blocked good ones),
tuned the autonomy limit on one set of cases, and tested it on a different one.

| Setup | Accuracy | Best limit | Sent to a human | P15 | **P50** | P85 | Per year (P50, 50k requests) | Beats all-human |
|---|---|---|---|---|---|---|---|---|
| RULES (real rules) | 79.2% | $5,000 | 32% | $2.92 | **$4.22** | $5.72 | $211k | 100% |
| AGENT-S (simulated) | 91.0% | $250 | 66% | $0.83 | **$1.56** | $2.45 | $78k | 98% |
| AGENT-M (simulated) | 97.4% | $1,000 | 41% | $1.85 | **$3.61** | $5.37 | $180k | 97% |
| AGENT-L (simulated) | 99.6% | $10,000 | 0% | $4.05 | **$7.73** | $12.59 | $387k | 94% |

* **A plain rules engine beat the weaker AI agents.** The rules baseline is worth $4.22 per request at the median;
  the small and mid-size simulated agents earn $1.56 and $3.61. An agent should be benchmarked against a rules baseline, not against doing nothing.
* **Only the strongest simulated agent clearly beat the rules** ($7.73 per request).
* **Accuracy alone is the wrong headline.** One missed $10,000 request wipes out the $6 review saving on more than 1,600 cheap approvals, so the limit is chosen by its 15th-percentile outcome: among the ten best policies by expected value, the one with the best worst-case-ish result.

> ### Read this before quoting any number
> The data is **synthetic** and `AGENT-S/M/L` are **simulated agent profiles** (documented parameters in `study/sim.py`), not measurements of any real model. `RULES` is a real rules engine.
> The code to run a real model on the same cases is `study/agents_real.py`; replace the simulated profiles with measured ones before claiming model performance.
> The point of this repo is the *method*, which transfers to real data.

## How it works

1. **Cases.** `make_cases` generates labelled purchase requests (duplicates, unverified vendors, banned items, over-budget, prompt injection, and a few residual frauds no rule can see). Each has a hidden truth, a dollar amount and a difficulty.
2. **Agents.** Each returns a verdict and a confidence. Simulated profiles succeed with probability sigmoid(skill - slope x difficulty), so hard cases fool them more, and confidence tracks that.
3. **Policy.** A request goes to a human if `amount > T` (the dollar limit) or `confidence < C`.
4. **Prices.** Human review $6; a wrongly approved bad request costs a share of its amount; a wrongly blocked good one costs $20 + 3%. All assumptions are in `study/sim.py`.
5. **Tune, then test.** (T, C) is tuned on 1,500 cases by *expected* cost (no noise from one lucky draw), then reported on a separate 500-case holdout.
6. **Uncertainty.** 600 Monte Carlo draws resample the cases, redraw which decisions are wrong, and vary human cost ($4-10) and loss size (x0.6-1.5). Reported as P15 / P50 / P85.

## The badge

`badge/ledger/` is a MicroPython app for the badge. Ledge, the pet, reads requests aloud in speech bubbles.
**Up/Down** sets the dollar limit, **Left/Right** reject/approve when a request is escalated to you, **Menu** shows the study's
results, and **shaking the badge** is a kill switch that sends everything to a human. Ledge gets promoted from Intern to CFO as you train it.
The app runs offline: results from the study are embedded.

Copy `badge/ledger/` into the `apps/` folder on the badge (open **Mass Storage** on the badge so the BADGER drive appears), then eject and open **ledger** from the menu.
It also runs in the official browser simulator at https://badger.github.io.

## Run it

```bash
pip install -r requirements.txt
python study/run_eval.py            # rebuilds study/results/results.json (about a second)
python study/make_badge_data.py     # compact data for the badge
python badge/build_app.py           # rebuilds badge/ledger/__init__.py
pytest -q tests                     # 6 tests
```
Results are seeded and reproducible: rerunning gives identical numbers.

## Limitations (please read)

* **Synthetic data.** Real purchase data is private, so real-world generalisation is unproven. Messiness (ambiguous cases, vague notes) is modelled only through a single difficulty score.
* **Simulated agents.** Real models fail in correlated ways (prompt injection, unusual vendors) that a difficulty score does not capture.
* **Calibration is assumed.** The confidence floor only helps if a real agent's confidence actually tracks its accuracy. Measure it.
* **Cost assumptions drive the answer.** Loss rates and the $6 review cost are stated, varied in the Monte Carlo, but not empirically derived.
* **One process.** Purchase approvals only; no multi-step agents, no adversaries adapting to the limit.
* **The badge sample is a 40-case demo reel**, not the full holdout.

## Layout
```
study/    cases, agents, cost model, evaluation, optional real-LLM adapter, results/
badge/    MicroPython app (app_body.py = source, ledger/ = built app)
tests/    engine tests
docs/     memo and screenshots
```

MIT licensed. Built on the GitHub Universe 2026 badge ([badger/home](https://github.com/badger/home)).
