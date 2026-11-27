import csv
import matplotlib.pyplot as plt
from statistics import mean

timestamps, latency = [], []
with open("latency.csv", newline="") as f:
    for row in csv.DictReader(f):
        timestamps.append(row["timestamp"])
        latency.append(float(row["rtt_ms"]))

print(f"Samples: {len(latency)}")
if latency:
    print(f"Average: {mean(latency):.2f} ms")
    print(f"Minimum: {min(latency):.2f} ms")
    print(f"Maximum: {max(latency):.2f} ms")

plt.plot(timestamps, latency, marker="o")
plt.xlabel("Timestamp")
plt.ylabel("Round-trip time (ms)")
plt.title("Mobile Network Latency Trend")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.show()
