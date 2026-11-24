"""SUPERSEDED — do not use.

This was the first multi-agent implementation (L4, L6, HY1). The agent templates in prompts/agents/
were later rewritten for the Llama-3.3-70B pipeline, and this module no longer matches them.

Canonical implementations (see results/pilot_rules_addendum_2026-11-24.md, point C):
- L4, L6:  notebooks/07_multi_agent_L4_L6.ipynb
- HY1, HY3: notebooks/08_hybrid_HY1_HY3.ipynb
- L1–L3:   src/sarcllm/pipelines/single_pass.py (unchanged)

The previous version of this file is kept in git history.
"""
raise ImportError(
    "sarcllm.pipelines.multi_agent is superseded: L4/L6 use notebook 07, HY1/HY3 use notebook 08 "
    "(see results/pilot_rules_addendum_2026-11-24.md)."
)