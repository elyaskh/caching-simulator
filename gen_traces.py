import json
import numpy as np

def gen_zipf_trace(n_requests=100_000, n_objects=5000, zipf_param=1.2, size_skew=1.0):
    ranks = np.arange(1, n_objects+1)
    probs = 1.0 / (ranks ** zipf_param)
    probs /= probs.sum()
    sizes = (np.random.pareto(a=size_skew, size=n_objects) + 1) * 100
    sizes = sizes.astype(int) +1
    with open('traces/zipf_trace.json1', 'w') as f:
        for _ in range(n_requests):
            obj = np.random.choice(n_objects, p=probs)
            request = {'id': int(obj), 'size': int(sizes[obj])}
            f.write(json.dumps(request) + '\n')

if __name__ == "__main__":
    import os
    os.makedirs('traces', exist_ok=True)
    gen_zipf_trace()
    print("Generated traces/zipf_trace.json1")