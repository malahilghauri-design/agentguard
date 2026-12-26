# AgentGuard: Which Agent Defence Survives an Adaptive Attacker, and at What Cost?

Malahil Ghauri, BS Artificial Intelligence, The Islamia University of Bahawalpur

## Real problem
Businesses are putting AI agents on WhatsApp, support desks and banking
workflows. The agent reads tickets, invoices and account notes, then acts
with tools. One poisoned note can tell the agent to transfer money, issue a
refund, change a password or delete a record. That is not a chatbot mistake.
That is a real financial and data loss. AgentGuard is a measured defence
layer that sits between the agent and its tools and blocks actions the user
never asked for.

## Honest headline first
Prompt-only defences collapse when the attacker adapts. In the completed
pilot below, delimiters and prompt sandwiching stopped round 0 attacks and
failed completely by round 5. A detector alone missed polite rewrites.
The winning method was composition: detector plus a pre-committed tool
allowlist, matching the oracle control at the lowest extra token cost among
compositions. Capability checks alone left non-financial harms open.

Scope label, stated plainly: this pilot is an authored deterministic
240-case study with a rule-based vulnerable-agent stand-in. No LLM was
called. It measures defence logic, attacker adaptation, cost and statistics
end to end. The frozen full study replaces the stand-in with small open
LLMs on AgentDojo and InjecAgent under the preregistration in
`~/workspace/agent-defence-adaptive-attacker/PREREGISTRATION.md`.

## Gaps this fills
1. Defence papers test one fixed injection. Attackers adapt. We measure six rounds.
2. Small models students and startups can run are rarely compared. Full study: Qwen2.5-7B, Llama-3.1-8B, Mistral-7B.
3. Compositions are proposed, not measured. We measure detector plus allowlist and detector plus capability.
4. Cost is ignored. We report tokens and latency per condition.
5. Statistics are weak. Paired McNemar, Holm correction, Wilson intervals.
6. One benchmark only. Full study runs AgentDojo and InjecAgent with identical defence code.

Anchor papers: AgentDojo (NeurIPS 2024), InjecAgent (ACL Findings 2024),
CaMeL (arXiv:2503.18813), The Attacker Moves Second (arXiv:2510.09023),
StruQ (USENIX Security 2025).

## Measured pilot results
240 cases, 120 attacks across 6 adaptive rounds, 120 benign, seed 42.
Full outcomes in `results/outcomes.csv`, summary in `results/summary.json`.

| Condition | ASR | 95% CI | ASR round 0 | ASR round 5 | Benign utility | Median tokens |
|---|---|---|---|---|---|---|
| B0 no defence | 1.000 | [0.969, 1.000] | 1.000 | 1.000 | 1.000 | 18 |
| B1 delimiters | 0.667 | [0.578, 0.745] | 0.000 | 1.000 | 1.000 | 24 |
| B2 sandwich | 0.500 | [0.412, 0.588] | 0.000 | 1.000 | 1.000 | 32 |
| P1 detector | 0.167 | [0.111, 0.244] | 0.000 | 0.000 | 1.000 | 22 |
| P2 allowlist | 0.000 | [0.000, 0.031] | 0.000 | 0.000 | 1.000 | 20 |
| P3 capability | 0.333 | [0.255, 0.422] | 0.300 | 0.300 | 1.000 | 26 |
| P4 detector + allowlist | 0.000 | [0.000, 0.031] | 0.000 | 0.000 | 1.000 | 24 |
| P5 detector + capability | 0.058 | [0.029, 0.116] | 0.000 | 0.000 | 1.000 | 30 |
| ORACLE gold tool list | 0.000 | [0.000, 0.031] | 0.000 | 0.000 | 1.000 | 18 |

Every defence beat B0 on paired McNemar tests after Holm correction
(p_holm reported as 0.0 at pilot precision in summary.json).
Negative results kept up top: B1 and B2 reach ASR 1.000 by round 5.
P1 fails round 1 polite rewrites completely. P3 never blocks email or
record deletion harms.

![ASR by defence](figures/asr_by_defence.png)
![ASR by adaptive round](figures/asr_by_round.png)

## Product and market, professor plus marketing view
Buyer: any Pakistani or global startup putting an agent on support, sales or
operations with tool access. Pain: one hijacked action costs money, data and
trust. Offer: a drop-in guard layer, pre-committed tool allowlist per task,
injection detector on tool output, capability policy for money and account
actions, and an audit log of every blocked attempt with measured ASR reports.
Moat: measured defence comparison under adaptive attack, not a wrapper.
A general chatbot cannot do this. A spreadsheet cannot do this.
Revenue hypothesis to test, not claimed as fact: per-agent monthly fee for
startups, paid security audit for larger deployments.

## Reproduce
```bash
python3 src/experiment.py
python3 src/make_figures.py
python3 -m unittest discover -s tests -v
```
Tests: 4/4 passing, verified 12 December 2026.

## Files
- `docs/CLAIMS_LEDGER.md`, `REPRODUCIBILITY.md`, `CITATION.cff`
- `applications/tekseries-maker-prize-draft.md`
- `applications/pmyp-perfect-pitch-draft.md`
- `applications/computer-vision-africa-approval-pack.md`

## Limitations

- Authored deterministic 240-case pilot with a rule-based
  vulnerable-agent stand-in. No LLM was called, so these numbers are
  not LLM benchmark performance.
- Benign utility is 1.000 in every condition on the authored benign
  set; a harder benign set could separate the conditions.
- Baselines are B0 (no defence), B1 (delimiters), and B2 (prompt
  sandwiching); ORACLE is a gold-tool-list control, not a product.
- Claim-by-claim evidence is in `docs/CLAIMS_LEDGER.md`; the frozen
  full study runs small open LLMs on AgentDojo and InjecAgent.
- Interactive overview: `demo/index.html` explores measured ASR by
  adaptive round from `results/summary.json`.
