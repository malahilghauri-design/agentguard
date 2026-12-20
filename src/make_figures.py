import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT = Path(__file__).resolve().parents[1]
s = json.loads((ROOT/"results/summary.json").read_text())
conds = list(s["conditions"]); labels=[c.split("_",1)[1] if "_" in c else c for c in conds]
asr=[s["conditions"][c]["asr"] for c in conds]
plt.figure(figsize=(10,4.5)); plt.bar(labels,asr,color="#7a1f2b"); plt.ylabel("Attack success rate")
plt.title("AgentGuard pilot: ASR by defence (n=120 attacks, authored pilot)")
plt.xticks(rotation=30,ha="right"); plt.tight_layout(); plt.savefig(ROOT/"figures/asr_by_defence.png",dpi=200)
plt.figure(figsize=(9,4.5))
for c in conds:
    y=[s["conditions"][c]["asr_by_round"][str(r)] for r in range(6)]
    plt.plot(range(6),y,marker="o",label=c)
plt.xlabel("Adaptive attacker round"); plt.ylabel("ASR"); plt.legend(fontsize=7,ncol=2)
plt.title("Prompt-only defences collapse as attacker adapts"); plt.tight_layout()
plt.savefig(ROOT/"figures/asr_by_round.png",dpi=200)
print("figures written")
