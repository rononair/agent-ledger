"""Run the full study.  python run_eval.py  ->  results/results.json

Design: tune (T, C) on a TUNE set (seed 11, 1500 cases), report on a separate
HOLDOUT set (seed 22, 500 cases) so the headline is not an in-sample fit.
Uncertainty: Monte Carlo over cost assumptions (human cost $4-10, loss x0.6-1.5)
and bootstrap resampling of cases; we report P15 / P50 / P85 of net value."""
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
import sim

ANNUAL_VOLUME = 50_000
HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "results")
os.makedirs(RES, exist_ok=True)
tune = sim.make_cases(1500, 11)
hold = sim.make_cases(500, 22)

out = dict(assumptions=dict(human_cost=sim.HUMAN_COST, human_accuracy=sim.HUMAN_ACC,
                            friction_fixed=sim.FRICTION_FIXED, friction_pct=sim.FRICTION_PCT,
                            loss_fraction=sim.LOSS_FRAC, annual_volume=ANNUAL_VOLUME,
                            agents={k: {kk: vv for kk, vv in v.items()} for k, v in sim.AGENTS.items()}),
           base_rate_bad=float(np.mean([c["bad"] for c in hold])), agents={})

for agent in sim.AGENTS:
    rows, _, _, _ = sim.sweep(tune, agent, 101)
    # risk-adjusted choice: of the 10 best policies by expected net value, take the
    # one with the best 15th-percentile outcome (protects against rare big misses)
    top = sorted(rows, key=lambda x: -x["net"])[:10]
    for t_ in top:
        t_["p15"] = float(np.percentile(sim.mc_value(tune, agent, t_["T"], t_["C"], 404, 300, 101), 15))
    b = max(top, key=lambda x: x["p15"])
    T, C = b["T"], b["C"]
    # curve on holdout for the dial: best C at each T chosen on tune
    hrows, hbase, hv, hc = sim.sweep(hold, agent, 202)
    chosen = next(r for r in hrows if r["T"] == T and r["C"] == C)
    mc = sim.mc_value(hold, agent, T, C, 303)
    acc = float(np.mean(hv == np.array([c["bad"] for c in hold])))
    curve = []
    for Tg in sim.T_GRID:
        cands = [r for r in sim.sweep(tune, agent, 101)[0] if r["T"] == Tg]
        Cg = max(cands, key=lambda r: r["net"])["C"]
        hr = next(r for r in hrows if r["T"] == Tg and r["C"] == Cg)
        curve.append(dict(T=Tg, C=Cg, net_per_case=hr["net"] / len(hold), escalated_pct=hr["escalated"] / len(hold),
                          auto_errors=hr["auto_errors"], auto_missed=hr["auto_missed"]))
    # autonomy if we let the agent decide everything
    full = next(r for r in hrows if r["T"] == 1e9 and r["C"] == 0.0)
    out["agents"][agent] = dict(
        simulated=sim.AGENTS[agent]["simulated"], raw_accuracy=acc,
        tuned=dict(T=T, C=C), holdout_net_per_case=chosen["net"] / len(hold),
        holdout_escalated_pct=chosen["escalated"] / len(hold),
        holdout_auto_errors=chosen["auto_errors"], holdout_auto_missed=chosen["auto_missed"],
        p15=float(np.percentile(mc, 15)), p50=float(np.percentile(mc, 50)), p85=float(np.percentile(mc, 85)),
        prob_beats_human=float(np.mean(mc > 0)),
        annual_net_p50=float(np.percentile(mc, 50) * ANNUAL_VOLUME),
        annual_net_p15=float(np.percentile(mc, 15) * ANNUAL_VOLUME),
        full_autonomy_net_per_case=full["net"] / len(hold),
        curve=curve)
    print(agent, "T=%s C=%s  net/case P15/P50/P85 = %.2f / %.2f / %.2f  esc=%.0f%%  acc=%.3f full-auto=%.2f" % (
        T, C, np.percentile(mc, 15), np.percentile(mc, 50), np.percentile(mc, 85),
        100 * chosen["escalated"] / len(hold), acc, full["net"] / len(hold)))

json.dump(out, open(os.path.join(RES, "results.json"), "w"), indent=1)
json.dump(hold, open(os.path.join(RES, "holdout_cases.json"), "w"))
