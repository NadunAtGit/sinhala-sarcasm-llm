"""Descriptive tables on C2 for the paper (addendum K7 item 4): per-100 counts, hybrid changes, routing,
the L4 literal/intended pattern and synthesis–intent agreement. Reads saved predictions only; no API calls.
Run from the repository root:  python scripts/c2_descriptive.py   → results/descriptive_C2/*.csv"""
import json
from pathlib import Path
import numpy as np, pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results" / "descriptive_C2"; OUT.mkdir(parents=True, exist_ok=True)
LAB = {"negative": 0, "neutral": 1, "positive": 2}
lab = lambda v: LAB.get(str(v).strip().lower(), -1) if v is not None and not (isinstance(v, float) and np.isnan(v)) else -1
SEEDS = [42, 43, 44]
ids = (ROOT / "data/eval_sets/test_C2.txt").read_text(encoding="utf-8").split()
G = pd.read_json(ROOT / "data/processed/test.jsonl", lines=True, dtype=False)
G["id"] = G["id"].astype(str); G = G.set_index("id").loc[ids].reset_index().sort_values("id").reset_index(drop=True)
IDS = G["id"].to_numpy(); Y = G["sentiment"].map(lab).to_numpy(); S = G["is_sarcastic"].astype(int).to_numpy() == 1

def run(rid):
    d = pd.DataFrame([json.loads(l) for l in open(ROOT / "runs" / rid / "predictions.jsonl", encoding="utf-8")])
    d["id"] = d["id"].astype(str); return d.drop_duplicates("id", keep="last").set_index("id")
def llm(rid, field="sentiment_pred"):
    d = run(rid); return np.array([lab(d.at[i, field]) if i in d.index and bool(d.at[i, "parse_ok"]) else (-1 if i in d.index else -2) for i in IDS]), d
def enc(name, s):
    d = pd.read_csv(ROOT / f"data/baselines/thesis_raw/{name}_s{s}_test_preds.csv"); d["id"] = d["id"].astype(str)
    d = d.set_index("id").loc[IDS]; return d["y_pred"].map(lambda v: int(v)).to_numpy(), d["sarc_pred"].to_numpy().astype(int)

P = {}
for name, short in (("exp6_large", "exp6"), ("exp7_large_multitask", "exp7"), ("exp8_large_hierarchical", "exp8"), ("exp9_large_oracle", "exp9")):
    for s in SEEDS: P[f"{short} s{s}"] = enc(name, s)[0]
SP7 = {s: enc("exp7_large_multitask", s)[1] for s in SEEDS}
RUNS = {"L1": "l1_test_main", "L2": "l2_test_main", "L3": "l3_test_main_k8", "L4": "l4_test_main_k8", "L6": "l6_test_main_k8",
        "A1": "a1_test_main_k8", "L4B": "l4b_test_main_k8", "L4C": "l4c_test_main_k8"}
RD = {}
for k, r in RUNS.items(): P[k], RD[k] = llm(r)
for c in ("HY1", "HY3", "HY1B", "HY1C"):
    for s in SEEDS:
        m, _ = llm(f"{c.lower()}_test_main_k8_s{s}", "llm_sentiment")
        p = P[f"exp7 s{s}"].copy(); r = SP7[s] == 1; p[r] = m[r]; P[f"{c} s{s}"] = p

# 1 · correct per 100, by gold class and sarcastic cells
def per100(p):
    ok = p != -2; c = (p == Y)
    f = lambda m: 100 * c[m & ok].mean() if (m & ok).any() else np.nan
    return {"overall": f(np.ones_like(S)), "neg": f(Y == 0), "neu": f(Y == 1), "pos": f(Y == 2), "sarcastic": f(S),
            "sarc_neg_of_162": int(c[S & (Y == 0) & ok].sum()), "sarc_neu_of_120": int(c[S & (Y == 1) & ok].sum()),
            "sarc_pos_of_118": int(c[S & (Y == 2) & ok].sum())}
rows = {"Always Negative": per100(np.zeros_like(Y))}
for k, p in P.items(): rows[k] = per100(p)
T = pd.DataFrame(rows).T
grp = T.groupby(T.index.str.replace(r" s\d+$", "", regex=True), sort=False).mean()
T.to_csv(OUT / "per100_per_seed.csv"); grp.round(2).to_csv(OUT / "per100.csv")

# 2 · routing and hybrid changes relative to exp7, by routed group
R = []
for s in SEEDS:
    r = SP7[s] == 1; b = P[f"exp7 s{s}"]
    for c in ("HY1", "HY3", "HY1B", "HY1C"):
        p = P[f"{c} s{s}"]
        for grp_name, m in (("true sarcastic", r & S), ("false positive", r & ~S)):
            w2r = int(((b != Y) & (p == Y) & m).sum()); r2w = int(((b == Y) & (p != Y) & m).sum())
            R.append({"hybrid": c, "seed": s, "group": grp_name, "routed": int(m.sum()), "wrong_to_right": w2r,
                      "right_to_wrong": r2w, "net": w2r - r2w, "changed_to_negative": int(((p != b) & (p == 0) & m).sum()),
                      "changed": int(((p != b) & m).sum())})
pd.DataFrame(R).to_csv(OUT / "hybrid_changes.csv", index=False)

# 3 · literal/intended pattern inside L4, L4B, L4C (gold-sarcastic Neutral+Positive)
L = []
for k in ("L4", "L4B", "L4C", "L6"):
    d = RD[k]; m = S & np.isin(Y, [1, 2])
    own = np.array([int(d.at[i, "is_sarcastic_raw"]) if i in d.index and d.at[i, "is_sarcastic_raw"] is not None and not pd.isna(d.at[i, "is_sarcastic_raw"]) else -1 for i in IDS])
    lit = np.array([lab(d.at[i, "literal_sentiment_pred"]) if i in d.index else -1 for i in IDS])
    p = P[k]
    for call in (1, 0):
        mm = m & (own == call); L.append({"system": k, "subset": f"sarcastic Neu+Pos, own sarcasm call = {call}", "n": int(mm.sum()), "negative": int((p[mm] == 0).sum())})
    mm = S & (own == 1) & (lit == 2); L.append({"system": k, "subset": "gold-sarcastic, own call sarcastic, literal Positive", "n": int(mm.sum()), "negative": int((p[mm] == 0).sum())})
    mm = m & (own == 1) & (lit == 2); L.append({"system": k, "subset": "sarcastic Neu+Pos, own call sarcastic, literal Positive", "n": int(mm.sum()), "negative": int((p[mm] == 0).sum())})
pd.DataFrame(L).to_csv(OUT / "literal_intended.csv", index=False)

# 4 · synthesis vs intent agent (L4, all comments)
d = RD["L4"]
intent = np.array([lab((d.at[i, "agents"] or {}).get("intent", {}).get("intended_sentiment")) if i in d.index and isinstance(d.at[i, "agents"], dict) and d.at[i, "agents"].get("intent") else -1 for i in IDS])
syn = P["L4"]; dis = (intent >= 0) & (syn != intent)
pd.DataFrame([{"agree_share": float(((intent >= 0) & (syn == intent)).sum() / (intent >= 0).sum()), "disagreements": int(dis.sum()),
               "synthesis_right": int((dis & (syn == Y)).sum()), "intent_right": int((dis & (intent == Y)).sum())}]).to_csv(OUT / "synthesis_vs_intent.csv", index=False)
print("written:", sorted(p.name for p in OUT.glob("*.csv")))
