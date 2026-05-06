import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
data = pd.read_csv("data/distillation_data.csv")

# ==================================================
# REFLUX VS PURITY
# ==================================================

plt.figure(figsize=(8,5))

plt.plot(
    data['Reflux'],
    data['Purity'],
    marker='o'
)

plt.xlabel("Reflux Ratio")

plt.ylabel("Purity (%)")

plt.title("Reflux Ratio vs Purity")

plt.grid(True)

plt.savefig(
    "images/reflux_vs_purity.png"
)

plt.show()

# ==================================================
# ENERGY VS PURITY
# ==================================================

plt.figure(figsize=(8,5))

plt.plot(
    data['Reboiler Duty'],
    data['Purity'],
    marker='o'
)

plt.xlabel("Reboiler Duty")

plt.ylabel("Purity (%)")

plt.title("Energy Consumption vs Purity")

plt.grid(True)

plt.savefig(
    "images/energy_vs_purity.png"
)

plt.show()