"""Analysis functions for the hybrid encoder–LLM study (Dev Plan §11).
All functions take a DataFrame with columns:
    id, post_id, y_true, y_pred (ints 0=neg 1=neu 2=pos), sarc_true (0/1), optional sarc_pred (0/1; -1 = none)
"""
from __future__ import annotations
import numpy as np
import pandas as pd
from scipy.stats import chi2

LABELS = {"negative": 0, "neutral": 1, "positive": 2}
NAMES = {v: k for k, v in LABELS.items()}


def to_int_label(x):
    if pd.isna(x):
        return -1
    if isinstance(x, (int, np.integer, float, np.floating)):
        return int(x)
    return LABELS[str(x).strip().lower()]


def macro_f1(y, p, n_cls=3):
    """Fast Macro-F1 (same definition as scikit-learn average='macro' over the classes present in y or p)."""
    y, p = np.asarray(y), np.asarray(p)
    ok = p >= 0
    cm = np.bincount(n_cls * y[ok] + p[ok], minlength=n_cls * n_cls).reshape(n_cls, n_cls)
    fn_extra = np.bincount(y[~ok], minlength=n_cls)          # unparsed predictions count as wrong
    tp = np.diag(cm).astype(float)
    fp = cm.sum(0) - tp
    fn = cm.sum(1) - tp + fn_extra
    present = (cm.sum(0) + cm.sum(1) + fn_extra) > 0
    denom = 2 * tp + fp + fn
    f1 = np.divide(2 * tp, denom, out=np.zeros_like(tp), where=denom > 0)
    return float(f1[present].mean())


def class_f1(y, p, cls):
    y, p = np.asarray(y), np.asarray(p)
    tp = np.sum((y == cls) & (p == cls)); fp = np.sum((y != cls) & (p == cls)); fn = np.sum((y == cls) & (p != cls))
    return float(2 * tp / (2 * tp + fp + fn)) if (2 * tp + fp + fn) else 0.0


def metrics(df: pd.DataFrame) -> dict:
    y, p, s = df.y_true.to_numpy(), df.y_pred.to_numpy(), df.sarc_true.to_numpy() == 1
    out = {"n": len(df), "sent_mf1": macro_f1(y, p), "acc": float(np.mean(y == p)),
           "f1_neg": class_f1(y, p, 0), "f1_neu": class_f1(y, p, 1), "f1_pos": class_f1(y, p, 2),
           "sarc_mf1": macro_f1(y[s], p[s]), "nonsarc_mf1": macro_f1(y[~s], p[~s])}
    out["penalty"] = out["nonsarc_mf1"] - out["sarc_mf1"]
    sn, sp, sg = s & (y == 1), s & (y == 2), s & (y == 0)
    out["neg_over_neu"] = float(np.mean(p[sn] == 0)) if sn.any() else np.nan     # truly Neutral sarcastic → Negative
    out["neg_over_pos"] = float(np.mean(p[sp] == 0)) if sp.any() else np.nan     # truly Positive sarcastic → Negative
    out["praise_as_pos"] = float(np.mean(p[sg] == 2)) if sg.any() else np.nan    # truly Negative sarcastic → Positive
    if "sarc_pred" in df and (df.sarc_pred >= 0).all():
        sp_ = df.sarc_pred.to_numpy()
        out["det_mf1"] = macro_f1(df.sarc_true.to_numpy(), sp_, n_cls=2)
        out["det_sarc_f1"] = class_f1(df.sarc_true.to_numpy(), sp_, 1)
        out["routing_recall"] = float(np.mean(sp_[s] == 1))
    return out


def _post_index(df):
    posts, inv = np.unique(df.post_id.to_numpy(), return_inverse=True)
    rows = [np.flatnonzero(inv == i) for i in range(len(posts))]
    return rows


def bootstrap(df_a: pd.DataFrame, metric: str, df_b: pd.DataFrame | None = None,
              n: int = 10_000, seed: int = 42) -> dict:
    """Post-level cluster bootstrap. With df_b: paired CI of metric(a) − metric(b), resampling the SAME posts."""
    a = df_a.sort_values("id").reset_index(drop=True)
    if df_b is not None:
        b = df_b.sort_values("id").reset_index(drop=True)
        assert (a.id.values == b.id.values).all(), "paired bootstrap needs identical ids"
    rows = _post_index(a)
    rng = np.random.default_rng(seed)
    point = metrics(a)[metric] - (metrics(b)[metric] if df_b is not None else 0.0)
    vals = np.empty(n)
    for i in range(n):
        pick = np.concatenate([rows[j] for j in rng.integers(0, len(rows), len(rows))])
        va = metrics(a.iloc[pick])[metric]
        vals[i] = va - (metrics(b.iloc[pick])[metric] if df_b is not None else 0.0)
    lo, hi = np.nanpercentile(vals, [2.5, 97.5])
    return {"metric": metric, "point": float(point), "ci_low": float(lo), "ci_high": float(hi),
            "excludes_zero": bool(lo > 0 or hi < 0), "n_posts": len(rows), "n_boot": n}


def mcnemar(df_a: pd.DataFrame, df_b: pd.DataFrame, subset: str | None = None) -> dict:
    """Continuity-corrected McNemar on sentiment correctness. subset: None | 'sarcastic' | 'nonsarcastic'."""
    a = df_a.sort_values("id").reset_index(drop=True); b = df_b.sort_values("id").reset_index(drop=True)
    assert (a.id.values == b.id.values).all()
    m = np.ones(len(a), bool)
    if subset == "sarcastic": m = a.sarc_true.to_numpy() == 1
    if subset == "nonsarcastic": m = a.sarc_true.to_numpy() == 0
    ca = (a.y_pred.to_numpy() == a.y_true.to_numpy())[m]; cb = (b.y_pred.to_numpy() == b.y_true.to_numpy())[m]
    only_a, only_b = int(np.sum(ca & ~cb)), int(np.sum(~ca & cb))
    stat = (abs(only_a - only_b) - 1) ** 2 / (only_a + only_b) if (only_a + only_b) else 0.0
    return {"only_a_correct": only_a, "only_b_correct": only_b, "chi2": float(stat), "p": float(chi2.sf(stat, 1))}


def holm(pvals: dict) -> dict:
    """Holm–Bonferroni adjusted p-values for a family {name: p}."""
    items = sorted(pvals.items(), key=lambda kv: kv[1])
    m, out, running = len(items), {}, 0.0
    for i, (k, p) in enumerate(items):
        running = max(running, min(1.0, (m - i) * p))
        out[k] = running
    return out


def load_preds(path, test_ids=None, post_map=None) -> pd.DataFrame:
    """Read a thesis-format prediction CSV and normalise columns."""
    d = pd.read_csv(path)
    d["id"] = d["id"].astype(str)
    d["y_true"] = d["y_true"].map(to_int_label); d["y_pred"] = d["y_pred"].map(to_int_label)
    if "sarc_pred" not in d: d["sarc_pred"] = -1
    if "post_id" not in d:
        assert post_map is not None, f"{path} has no post_id column — pass post_map"
        d["post_id"] = d["id"].map(post_map)
    d["post_id"] = d["post_id"].astype(str)
    if test_ids is not None:
        assert set(d.id) == set(test_ids), f"{path}: ids differ from the test split"
    return d[["id", "post_id", "y_true", "y_pred", "sarc_true", "sarc_pred"]]
