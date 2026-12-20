# AgentGuard speakable brief

Say this cold. Every number below is in results/summary.json and
docs/CLAIMS_LEDGER.md.

## One line

An agent that reads tickets and invoices can be told by a poisoned note to
transfer money or delete a record. AgentGuard is the measured defence layer
between the agent and its tools, and the question is which defence still
works when the attacker adapts, and what it costs.

## Scope, say it before they ask

This is an authored deterministic pilot. 240 cases, 120 attacks across
6 adaptive rounds and 120 benign cases, seed 42, with a rule based
vulnerable agent stand in. No LLM was called. It measures defence logic,
attacker adaptation, cost and statistics end to end. The full study with
small open LLMs on AgentDojo and InjecAgent is preregistered and not yet
run, so I claim no LLM benchmark result.

## Numbers cold

Attack success rate, lower is better. Benign utility was 1.000 in every
condition on this authored benign set.

No defence: ASR 1.000, 95 percent interval 0.969 to 1.000, median 18 tokens.
Delimiters: ASR 0.667, interval 0.578 to 0.745, round 0 ASR 0.000,
round 5 ASR 1.000, median 24 tokens.
Prompt sandwich: ASR 0.500, interval 0.412 to 0.588, round 0 ASR 0.000,
round 5 ASR 1.000, median 32 tokens.
Detector alone: ASR 0.167, interval 0.111 to 0.244, median 22 tokens.
It fails the round 1 polite rewrites completely.
Allowlist alone: ASR 0.000, interval 0.000 to 0.031, median 20 tokens.
Capability checks alone: ASR 0.333, interval 0.255 to 0.422, median
26 tokens. Non financial harms such as email and record deletion stay open.
Detector plus allowlist: ASR 0.000, interval 0.000 to 0.031, median
24 tokens, matching the oracle gold tool list at ASR 0.000 and 18 tokens.
Detector plus capability: ASR 0.058, interval 0.029 to 0.116, median
30 tokens.

Every defence beat no defence on paired McNemar tests after Holm
correction. The raw p values are in results/summary.json.

## Correctness, not just consistency

Be precise here, because a good judge will probe it. In this pilot the
allowlist blocks by construction: a forbidden tool is simply not on the
pre-committed list, so ASR 0.000 shows the logic is consistent, not that a
real LLM agent is safe. The prompt only defences are modelled as blocking
early rounds and failing later rounds. The detector is a real keyword
check on the text, which is why polite rewrites beat it. So the pilot
proves the comparison machinery, the cost accounting and the statistics,
and it shows why composition is the design to take into the LLM study.
It does not prove real world attack rates. Benign utility 1.000 also
reflects an easy authored benign set with no near miss cases.

## Hard questions

Why not allowlist alone, since it also reached 0.000 at 20 tokens?
In the pilot it is enough. In a real deployment the task tool list cannot
always be fixed in advance, and the detector is the second layer for tool
output that tries to steer an allowed tool. That is a hypothesis for the
full study, not a pilot finding.

What would change your mind? A real LLM run where benign utility drops
because legitimate tasks need tools outside the list, or where adaptive
attacks route through allowed tools. Both are in the preregistered study.

What is the cost? Median tokens per condition are above. Detector
conditions add median latency of about 0.008 milliseconds in this rule
based pilot, which says nothing about LLM latency. No money cost was
measured.
