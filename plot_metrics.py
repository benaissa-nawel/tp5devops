import matplotlib.pyplot as plt

# Your 4 recorded checkpoints
timestamps = ["Relevé 1 (t1)", "Relevé 2 (t2)", "Relevé 3 (t3)", "Relevé 4 (t4)"]
predictions = [7, 11, 15, 19]
avg_latency_ms = [13.27, 13.50, 13.96, 14.36]

fig, ax1 = plt.subplots(figsize=(8, 4.5))

# Left axis: Cumulative predictions
ax1.set_xlabel("Relevés temporels")
ax1.set_ylabel("Nombre de prédictions (ids_requests_total)", color="tab:blue")
line1 = ax1.plot(
    timestamps, predictions, marker="o", linewidth=2,
    color="tab:blue", label="Prédictions cumulées (ids_requests_total)"
)
ax1.tick_params(axis="y", labelcolor="tab:blue")
ax1.set_ylim(0, 22)
ax1.grid(True, linestyle=":", alpha=0.6)

# Right axis: Average prediction latency
ax2 = ax1.twinx()
ax2.set_ylabel("Temps de réponse moyen (ms)", color="tab:orange")
line2 = ax2.plot(
    timestamps, avg_latency_ms, marker="s", linestyle="--", linewidth=2,
    color="tab:orange", label="Temps de réponse moyen (ms)"
)
ax2.tick_params(axis="y", labelcolor="tab:orange")
ax2.set_ylim(0, 25)

# Combined legend
lines = line1 + line2
labels = [l.get_label() for l in lines]
ax1.legend(lines, labels, loc="upper left")

plt.title("Monitoring SecureIDS : Évolution des prédictions et du temps de réponse")
fig.tight_layout()
plt.savefig("graphique_monitoring.png", dpi=150)
plt.show()