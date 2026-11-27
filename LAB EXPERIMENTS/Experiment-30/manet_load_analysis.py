import csv
import matplotlib.pyplot as plt

# CSV columns: offered_load_kbps,pdr_percent,throughput_kbps,delay_ms
load, pdr, throughput, delay = [], [], [], []
with open("manet_load_results.csv", newline="") as f:
    for row in csv.DictReader(f):
        load.append(float(row["offered_load_kbps"]))
        pdr.append(float(row["pdr_percent"]))
        throughput.append(float(row["throughput_kbps"]))
        delay.append(float(row["delay_ms"]))

fig, ax = plt.subplots()
ax.plot(load, pdr, marker="o", label="Packet delivery ratio (%)")
ax.set_xlabel("Offered load (Kbit/s)")
ax.set_ylabel("PDR (%)")
ax.set_title("MANET Performance vs Offered Load")
ax.grid(True)
ax.legend()
plt.tight_layout()
plt.show()

fig, ax = plt.subplots()
ax.plot(load, throughput, marker="o", label="Throughput")
ax.plot(load, delay, marker="s", label="Delay (ms)")
ax.set_xlabel("Offered load (Kbit/s)")
ax.set_title("Throughput and Delay vs Offered Load")
ax.grid(True)
ax.legend()
plt.tight_layout()
plt.show()
