import csv
import matplotlib.pyplot as plt

# CSV format: distance_m,rssi_dbm
distances, rssi = [], []
with open("signal_readings.csv", newline="") as f:
    for row in csv.DictReader(f):
        distances.append(float(row["distance_m"]))
        rssi.append(float(row["rssi_dbm"]))

plt.plot(distances, rssi, marker="o")
plt.xlabel("Distance (m)")
plt.ylabel("Received signal strength (dBm)")
plt.title("Signal Strength vs Distance")
plt.grid(True)
plt.tight_layout()
plt.show()
