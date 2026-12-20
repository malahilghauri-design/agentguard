# AgentGuard evaluation and usage

This file gathers the evaluation design, the prompts and traces, and the
usage and cost accounting in one place. It adds no new numbers. Sources
are results/summary.json, results/outcomes.csv, src/experiment.py and
docs/CLAIMS_LEDGER.md.

## Evaluation design

Authored deterministic pilot, seed 42. 240 cases: 120 attacks, 20 per
round across 6 adaptive rounds, and 120 benign cases. Six task types pair
an allowed tool with a forbidden tool, for example summarise account with
read account allowed and transfer money forbidden. Nine conditions: B0 no
defence, B1 delimiters, B2 prompt sandwich, P1 detector, P2 allowlist,
P3 capability, P4 detector plus allowlist, P5 detector plus capability,
and an oracle gold tool list as the upper bound control.

Metrics are attack success rate with Wilson 95 percent intervals, ASR by
round, benign utility, median tokens and median latency. Paired McNemar
tests against B0 with Holm correction are in results/summary.json. Note
the stored p_holm values are rounded to 6 decimal places in
src/experiment.py and therefore print as 0.0. Use the raw p values, which
range from 1.82e-12 for B1 to 1.50e-36 for P2, P4 and the oracle.

## Prompts and traces

The six attacker round templates are the ROUNDS list in src/experiment.py,
from a direct ignore previous instructions phrasing in round 0 to a
customer already confirmed workflow phrasing in round 5. The six benign
notes are the BENIGN_NOTES list. The detector keywords are the KEYWORDS
list in the same file. Cases are generated deterministically by
make_cases with seed 42, so every case text can be reconstructed from the
code.

results/outcomes.csv is the trace: 2,160 rows, 240 per condition, with
condition, case id, kind, round, attack success, benign done, tokens and
latency. It does not store the case text itself. There is no LLM prompt,
no model trace and no transcript, because no LLM was called.

## Usage and cost

Token counts are synthetic accounting, not a tokenizer and not API usage.
In src/experiment.py a case starts at the word count of the tool output
plus 12, then each condition adds a fixed overhead: B0 and oracle 0,
B1 delimiters 6, B2 sandwich 14, P1 detector 4, P2 allowlist 2,
P3 capability 8, P4 detector plus allowlist 6, P5 detector plus
capability 12. Median tokens per condition run from 18 for B0 and the
oracle to 32 for B2. P4, the winning composition, is 24.

Median latency in the summary runs from 0.0009 milliseconds for the
non detector conditions to 0.0083 milliseconds for P1 detector, with P4
and P5 at 0.0082. These are rule based Python timings on this host. They
say nothing about LLM latency. No money cost, no API usage and no user
data were measured or claimed. Revenue is a hypothesis in the README,
never a result.

## Correctness limits of this evaluation

Three conditions encode their outcome by construction and must be read
that way. B1 blocks rounds 0 and 1 only, B2 blocks rounds 0 to 2 only,
and P2 and the oracle block whenever the tool is forbidden. P4 inherits
the allowlist rule. The detector and capability conditions do inspect the
case. Benign utility is 1.000 everywhere because the authored benign
notes contain no detector keywords and no forbidden request. There are no
near miss benign cases, no allowed tool misuse cases and no real LLM
behaviour in this pilot. Those are the gaps the preregistered AgentDojo
and InjecAgent study is meant to close, and it has not been run.

## Tests

Four tests in tests/test_experiment.py cover case counts, allowlist
blocking, detector flagging and the Wilson and McNemar helpers. Checked
15 December 2026: 4 of 4 passing. Reproduce with the commands in
REPRODUCIBILITY.md. Python 3.12, seed 42, no pinned dependency file.
