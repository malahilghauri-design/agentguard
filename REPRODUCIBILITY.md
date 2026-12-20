# Reproducibility
Seed 42. Python 3.12. No LLM called in pilot. Entry points:
`python3 src/experiment.py` writes results/outcomes.csv and summary.json.
`python3 src/make_figures.py` writes both PNG figures from summary.json.
`python3 -m unittest discover -s tests -v` 4 tests.
Frozen full-study protocol: ~/workspace/agent-defence-adaptive-attacker/PREREGISTRATION.md
Models planned Qwen2.5-7B, Llama-3.1-8B, Mistral-7B on AgentDojo and InjecAgent, Kaggle GPU.
Snapshot date 12 December 2026.
