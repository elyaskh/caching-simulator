# Caching Strategy Simulator

This project simulates and compares three cache replacement strategies (LRU, LFU, and a Size-Aware GreedyDual-style policy) using a synthetic Zipf-like workload.  
The goal is to explore how different caching algorithms behave under realistic access patterns and how hit rate changes as cache capacity increases.

---

## Overview

The project includes three main components:

1. **gen_traces.py**  
   Generates a synthetic access trace of object requests.  
   Access popularity follows a Zipf distribution and object sizes follow a Pareto-like distribution.

2. **simulator.py**  
   Implements the following caching algorithms:
   - LRU (Least Recently Used)  
   - LFU (Least Frequently Used)  
   - SIZE (Size-Aware, similar to GreedyDual-Size)

3. **run_experiments.py**  
   Runs the simulator across several cache sizes and outputs hit rate results and plots.

---

## Project Structure

Caching/
├─ gen_traces.py
├─ simulator.py
├─ run_experiments.py
├─ traces/
├─ plots/
└─ README.md


- `traces/` is created automatically and stores generated request traces.  
- `plots/` is created automatically and stores output graphs.

---

## How to Run

### 1. Generate the request trace


python gen_traces.py


This will create `traces/zipf_trace.jsonl`.

### 2. Run a single caching policy

python simulator.py --trace traces/zipf_trace.jsonl --policy LRU --capacity 100000


Available policies: `LRU`, `LFU`, `SIZE`.

### 3. Run experiments and generate plots


python run_experiments.py


A plot named `hit_rate_vs_capacity.png` will be saved in the `plots/` directory.

---

## Example Results

Example hit rates for cache capacities between 20,000 and 500,000 bytes:

| Capacity (bytes) | LRU   | LFU   | SIZE  |
|------------------|-------|-------|-------|
| 20,000           | 0.530 | 0.676 | 0.635 |
| 50,000           | 0.623 | 0.716 | 0.706 |
| 100,000          | 0.689 | 0.766 | 0.786 |
| 200,000          | 0.751 | 0.800 | 0.836 |
| 500,000          | 0.831 | 0.863 | 0.913 |

The Size-Aware strategy provided the highest hit rate at larger cache capacities, indicating that incorporating object size into eviction decisions improves performance under mixed workloads.

---

## Notes

This is a small standalone experiment intended to understand caching policies, workload modeling, and trace-driven simulation.  
It can be extended with cost models, adaptive policies, multi-tenant scenarios, or real-world access traces.


* ChatGPT has been used to style, add comments and to write this README file.