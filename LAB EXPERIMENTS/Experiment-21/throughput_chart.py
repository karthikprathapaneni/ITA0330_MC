import time
import psutil
import matplotlib.pyplot as plt
from collections import deque

WINDOW = 30
times, rates = deque(maxlen=WINDOW), deque(maxlen=WINDOW)
previous = psutil.net_io_counters()
start = time.time()

plt.ion()
fig, ax = plt.subplots()
line, = ax.plot([], [], marker="o")
ax.set_title("Live Network Throughput")
ax.set_xlabel("Time (s)")
ax.set_ylabel("Throughput (Kbit/s)")
ax.grid(True)

try:
    while True:
        time.sleep(1)
        current = psutil.net_io_counters()
        delta = (current.bytes_recv - previous.bytes_recv) + (current.bytes_sent - previous.bytes_sent)
        previous = current
        times.append(time.time() - start)
        rates.append(delta * 8 / 1000)  # one-second interval
        line.set_data(list(times), list(rates))
        ax.relim()
        ax.autoscale_view()
        plt.pause(0.01)
except KeyboardInterrupt:
    pass
