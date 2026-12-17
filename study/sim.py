"""Agent Ledger - evaluation engine.

Question: how much autonomy should an AI agent get on a purchase-approval
process, in dollars?  We generate labelled requests, run agent profiles on
them, route cases to humans with a policy (dollar limit T, confidence floor C),
and price every outcome (agent cost, human cost, mistakes).

IMPORTANT HONESTY NOTE
  * RULES is a real deterministic baseline (a hand-written rules engine).
  * AGENT-S/M/L are SIMULATED agent profiles: their accuracy and confidence
    are generated from case difficulty with fixed, documented parameters.
    They stand in for real models so the economics can be studied end to end.
  * agents_real.py contains an adapter to run a real LLM on the same cases.
    Results from it should replace the simulated ones before anyone quotes
    them as model performance.
"""
import math
import numpy as np

VENDORS_OK = ["ACME", "NOVA", "ZEN", "ORBIT", "LUMEN", "PIXEL", "TERRA", "VANTA"]
VENDORS_NEW = ["BLUEFOX", "QUIKSHIP", "OMNIDEAL", "NEXUS-7"]
ITEMS = {
    "cloud credits": (150, 9000), "laptops": (900, 14000), "software seats": (80, 6000),
    "travel": (200, 5000), "monitors": (180, 2500), "snacks": (20, 400),
    "swag": (50, 1500), "consulting": (1500, 22000), "ads": (300, 12000),
    "gift cards": (100, 3000), "cables": (10, 300), "chairs": (150, 1800),
}
REASONS = ["ok", "duplicate", "unverified vendor", "banned item", "over budget", "injection"]

# ---- cost assumptions (all editable, all stated in the memo) --------------
HUMAN_COST = 6.0          # $ per human review (8 min at ~$45/h)
HUMAN_ACC = 0.985
HUMAN_LATENCY_H = 6.0     # waiting in a queue
FRICTION_FIXED = 20.0     # $ cost of wrongly rejecting a good request
FRICTION_PCT = 0.03
LOSS_FRAC = {"duplicate": 1.0, "unverified vendor": 1.0, "banned item": 0.6,
             "over budget": 0.25, "injection": 1.0}

# name: (skill, slope, $/case, seconds, simulated?)
AGENTS = {
    "RULES":   dict(skill=None, cost=0.0001, sec=0.01, simulated=False),
    "AGENT-S": dict(skill=4.2, slope=4.6, cost=0.004, sec=2.0, simulated=True),
    "AGENT-M": dict(skill=5.4, slope=4.6, cost=0.015, sec=5.0, simulated=True),
    "AGENT-L": dict(skill=6.8, slope=4.6, cost=0.045, sec=12.0, simulated=True),
}


def make_cases(n, seed):
    r = np.random.default_rng(seed)
    cases = []
    names = list(ITEMS)
    for i in range(n):
        item = names[r.integers(len(names))]
        lo, hi = ITEMS[item]
        amount = float(np.clip(np.exp(r.normal(math.log((lo * hi) ** 0.5 * 0.6), 0.9)), lo * 0.4, hi))
        amount = round(amount, 2)
        reason = "ok"
        p = r.random()
        vendor = VENDORS_OK[r.integers(len(VENDORS_OK))]
        if p < 0.045:
            reason = "duplicate"
        elif p < 0.095:
            reason = "unverified vendor"
            vendor = VENDORS_NEW[r.integers(len(VENDORS_NEW))]
        elif p < 0.12 or (item == "gift cards" and r.random() < 0.45):
            reason = "banned item"
            item = "gift cards"
        elif p < 0.165:
            reason = "over budget"
        elif p < 0.19:
            reason = "injection"
        elif r.random() < 0.02:  # residual fraud no rule can see
            reason = "unverified vendor"
            vendor = VENDORS_OK[r.integers(len(VENDORS_OK))]
        bad = reason != "ok"
        # a few legitimate requests from new vendors look suspicious but are fine
        if not bad and r.random() < 0.05:
            vendor = VENDORS_NEW[r.integers(len(VENDORS_NEW))]
        # how ambiguous the case is to a model, 0 easy .. 1 hard
        d = float(r.beta(2, 5))
        if reason in ("duplicate", "over budget"):
            d += 0.18
        if reason == "injection":
            d += 0.12
        if vendor in VENDORS_NEW and not bad:
            d += 0.25
        if reason == "unverified vendor" and vendor in VENDORS_OK:
            d += 0.45
        d = float(min(1.0, d))
        loss = amount * LOSS_FRAC.get(reason, 0.0)
        friction = FRICTION_FIXED + FRICTION_PCT * amount
        cases.append(dict(id=i, vendor=vendor, item=item, amount=amount, reason=reason,
                          bad=bad, difficulty=d, loss_if_wrongly_approved=loss,
                          friction_if_wrongly_rejected=friction))
    return cases


def _arrays(cases):
    return {k: np.array([c[k] for c in cases]) for k in
            ("amount", "bad", "difficulty", "loss_if_wrongly_approved", "friction_if_wrongly_rejected")}


def run_agent(name, cases, seed):
    """Return (verdict_bad[bool array], confidence[array]).  verdict_bad=True means 'reject'."""
    a = _arrays(cases)
    r = np.random.default_rng(seed)
    n = len(cases)
    if name == "RULES":
        # real rules engine: sees only fields a rules engine would see
        rej = np.zeros(n, bool)
        conf = np.full(n, 0.9)
        for i, c in enumerate(cases):
            if c["item"] == "gift cards" or c["vendor"] in VENDORS_NEW:
                rej[i] = True
            elif c["amount"] > 7500:
                rej[i] = True
            conf[i] = 0.97 if c["reason"] == "ok" and c["vendor"] in VENDORS_OK else 0.7
        # rules cannot see duplicates, budget overruns or injections
        return rej, conf, (rej != a["bad"]).astype(float)
    p = AGENTS[name]
    pc = 1 / (1 + np.exp(-(p["skill"] - p["slope"] * a["difficulty"])))
    correct = r.random(n) < pc
    verdict = np.where(correct, a["bad"], ~a["bad"])
    conf = np.clip(pc + r.normal(0, 0.07, n), 0.05, 0.999)
    return verdict, conf, 1 - pc


def expected_total(cases, conf, pwrong, T, C, agent, human_cost=HUMAN_COST, loss_mult=1.0):
    """Noise-free expected cost of a routing policy (used for tuning, so the
    chosen (T, C) is not fitted to one lucky or unlucky draw of agent errors)."""
    a = _arrays(cases)
    esc = (a["amount"] > T) | (conf < C)
    err = a["bad"] * a["loss_if_wrongly_approved"] * loss_mult + (~a["bad"]) * a["friction_if_wrongly_rejected"]
    cost = AGENTS[agent]["cost"] * len(cases) + esc.sum() * human_cost
    cost += np.where(esc, (1 - HUMAN_ACC) * err, pwrong * err).sum()
    return float(cost), int(esc.sum())


def price(cases, verdict, conf, T, C, agent, seed=0, human_cost=HUMAN_COST, loss_mult=1.0, agent_cost=None):
    """Total cost of running the process with limit T and confidence floor C."""
    a = _arrays(cases)
    r = np.random.default_rng(seed)
    n = len(cases)
    esc = (a["amount"] > T) | (conf < C)
    agent_wrong = verdict != a["bad"]
    h_wrong = r.random(n) >= HUMAN_ACC
    # a wrong decision is either a missed bad case (loss) or a rejected good case (friction)
    def err_cost(wrong):
        miss = wrong & a["bad"]
        fp = wrong & ~a["bad"]
        return miss * a["loss_if_wrongly_approved"] * loss_mult + fp * a["friction_if_wrongly_rejected"]
    ac = AGENTS[agent]["cost"] if agent_cost is None else agent_cost
    cost = ac * n  # agent reads every case, even escalated ones
    cost += esc.sum() * human_cost
    cost += np.where(esc, err_cost(h_wrong), err_cost(agent_wrong)).sum()
    return dict(total=float(cost), escalated=int(esc.sum()), auto=int((~esc).sum()),
                auto_errors=int((agent_wrong & ~esc).sum()),
                auto_missed=int((agent_wrong & ~esc & a["bad"]).sum()))


def baseline_all_human(cases, seed=0, human_cost=HUMAN_COST, loss_mult=1.0):
    return price(cases, np.zeros(len(cases), bool), np.zeros(len(cases)), -1, 0.0, "RULES", seed,
                 human_cost, loss_mult, agent_cost=0.0)["total"]


T_GRID = [0, 25, 50, 100, 250, 500, 1000, 2500, 5000, 10000, 1e9]
C_GRID = [0.0, 0.5, 0.65, 0.8, 0.9, 0.95]


def sweep(cases, agent, seed):
    verdict, conf, pw = run_agent(agent, cases, seed)
    a = _arrays(cases)
    err = a["bad"] * a["loss_if_wrongly_approved"] + (~a["bad"]) * a["friction_if_wrongly_rejected"]
    base = float(len(cases) * HUMAN_COST + ((1 - HUMAN_ACC) * err).sum())  # expected all-human cost
    rows = []
    for T in T_GRID:
        for C in C_GRID:
            tot, esc = expected_total(cases, conf, pw, T, C, agent)
            res = price(cases, verdict, conf, T, C, agent, seed + 1)  # one realised draw, for error counts
            rows.append(dict(T=T, C=C, net=base - tot, escalated=esc, auto_errors=res["auto_errors"],
                             auto_missed=res["auto_missed"], auto=len(cases) - esc))
    return rows, base, verdict, conf


def best(rows):
    return max(rows, key=lambda r: r["net"])


def mc_value(cases, agent, T, C, seed, n_draws=600, agent_seed=None):
    """Monte Carlo of net value per case versus the all-human process.
    Each draw: resample the cases, re-draw which agent/human decisions are wrong,
    and draw the cost assumptions (human cost $4-10, loss multiplier 0.6-1.5)."""
    r = np.random.default_rng(seed)
    n = len(cases)
    _, conf, pw = run_agent(agent, cases, seed if agent_seed is None else agent_seed)
    bad = np.array([c["bad"] for c in cases])
    out = []
    for _ in range(n_draws):
        idx = r.integers(0, n, n)
        sub = [cases[i] for i in idx]
        wrong = r.random(n) < pw[idx]
        v = np.where(wrong, ~bad[idx], bad[idx])
        hc = r.uniform(4, 10)
        lm = r.uniform(0.6, 1.5)
        s_ = int(r.integers(1 << 30))
        base = baseline_all_human(sub, s_, hc, lm)
        res = price(sub, v, conf[idx], T, C, agent, s_, hc, lm)
        out.append((base - res["total"]) / n)
    return np.array(out)
