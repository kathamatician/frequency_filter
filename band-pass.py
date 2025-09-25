import pandas as pd
import matplotlib.pyplot as plt

# Load data from CSV
df = pd.read_csv("band-pass.csv")

# Create plot
plt.figure(figsize=(8,6))

plt.plot(df["frequency_Hz"], df["ch2_over_ch1_V_per_V"], marker="o", label="Band-pass")

# Labeling
plt.xlabel("Frequency [Hz]")
plt.ylabel("Gain (Vout / Vin)")
plt.title("Frequency Response of Band-pass Filter")
plt.xscale("log")  # log scale is standard for frequency response
plt.ylim(0, 1.2)
plt.grid(True, which="both", linestyle="--", linewidth=0.7)
plt.legend()

# Save plot
plt.savefig("band_pass_response.png", dpi=300)
plt.show()
