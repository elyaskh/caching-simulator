import json
from simulator import run_simulator
import matplotlib.pyplot as plt
import os

trace = 'traces/zipf_trace.json1'
capacities = [20_000, 50_000, 100_000, 200_000, 500_000]  # bytes
policies = ['LRU','LFU','SIZE']

results = {}
for p in policies:
    results[p] = {'cap':[], 'hit':[], 'bytes_hit':[]}
    for c in capacities:
        out = run_simulator(trace, p, c)
        print(p, c, out['hit_rate'])
        results[p]['cap'].append(c)
        results[p]['hit'].append(out['hit_rate'])
        results[p]['bytes_hit'].append(out['bytes_hit'])

for p in policies:
    plt.plot(results[p]['cap'], results[p]['hit'], marker='o', label=p)
plt.xlabel('Cache capacity (bytes)')
plt.ylabel('Hit rate')
plt.xscale('log')
plt.legend()

os.makedirs('plots', exist_ok=True)

plt.savefig('plots/hit_rate_vs_capacity.png')
plt.show()