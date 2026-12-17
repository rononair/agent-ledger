import os, sys, json
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "study"))
import sim

def test_reproducible():
    assert sim.make_cases(200, 5) == sim.make_cases(200, 5)

def test_base_rate_and_ranges():
    cs = sim.make_cases(4000, 1)
    rate = np.mean([c["bad"] for c in cs])
    assert 0.14 < rate < 0.26
    assert all(c["amount"] > 0 and 0 <= c["difficulty"] <= 1 for c in cs)

def test_all_human_policy_equals_baseline():
    cs = sim.make_cases(500, 3)
    rows, base, _, _ = sim.sweep(cs, "AGENT-M", 9)
    r0 = [r for r in rows if r["T"] == 0 and r["C"] == 0.0][0]
    assert abs(r0["net"]) < 0.01 * len(cs) * 6      # T=0 means everything escalated: ~ -agent cost only
    assert r0["escalated"] == len(cs)

def test_expected_matches_monte_carlo():
    cs = sim.make_cases(1500, 4)
    rows, base, v, conf = sim.sweep(cs, "AGENT-M", 9)
    pick = [r for r in rows if r["T"] == 1000 and r["C"] == 0.8][0]
    mc = sim.mc_value(cs, "AGENT-M", 1000, 0.8, 9, 300)
    # the MC also varies cost assumptions symmetrically around the base case, so means should be close
    assert abs(mc.mean() - pick["net"] / len(cs)) < 1.2

def test_stronger_agent_not_worse_at_full_autonomy():
    cs = sim.make_cases(3000, 6)
    nets = {}
    for a in ("AGENT-S", "AGENT-M", "AGENT-L"):
        rows, *_ = sim.sweep(cs, a, 9)
        nets[a] = [r for r in rows if r["T"] == 1e9 and r["C"] == 0.0][0]["net"]
    assert nets["AGENT-S"] < nets["AGENT-M"] < nets["AGENT-L"]

def test_results_file_consistent():
    r = json.load(open(os.path.join(os.path.dirname(__file__), "..", "study", "results", "results.json")))
    for a, v in r["agents"].items():
        assert v["p15"] <= v["p50"] <= v["p85"]
