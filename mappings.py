import pandas as pd
import matplotlib.pyplot as plt

# Load data from CSV
df = pd.read_csv("data.csv")

# Split by filter type
lp = df[df["filter_type"] == "low-pass"]
hp = df[df["filter_type"] == "high-pass"]

# Create plot
plt.figure(figsize=(8,6))

plt.plot(lp["frequency_Hz"], lp["ch2_over_ch1_V_per_V"], marker="o", label="Low-pass")
plt.plot(hp["frequency_Hz"], hp["ch2_over_ch1_V_per_V"], marker="s", label="High-pass")

# Labeling
plt.xlabel("Frequency [Hz]")
plt.ylabel("Gain (Vout / Vin)")
plt.title("Frequency Response of Filters")
plt.xscale("log")  # log scale is standard for frequency response
plt.ylim(0, 1.2)
plt.grid(True, which="both", linestyle="--", linewidth=0.7)
plt.legend()

# Save plot
plt.savefig("filter_response.png", dpi=300)
plt.show()
