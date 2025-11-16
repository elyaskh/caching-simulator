import json
from collections import OrderedDict, defaultdict, Counter
import heapq
import argparse

class LRUCache:
    def __init__(self, capacity_bytes):
        self.capacity = capacity_bytes
        self.cache = OrderedDict()
        self.used = 0
        self.hits = 0
        self.requests = 0
        self.bytes_hit = 0

    def request(self, obj_id, size):
        self.requests += 1
        if obj_id in self.cache:
            self.hits += 1
            self.bytes_hit += size
            self.cache.move_to_end(obj_id)
            return True
        while self.used + size > self.capacity and self.cache:
            old_id, old_size = self.cache.popitem(last=False)
            self.used -= old_size
        if size <= self.capacity:
            self.cache[obj_id] = size
            self.used += size
        return False

class LFUCache:
    def __init__(self, capacity_bytes):
        self.capacity = capacity_bytes
        self.freq = defaultdict(int)
        self.cache = {} 
        self.used = 0
        self.hits = 0
        self.requests = 0
        self.bytes_hit = 0

    def request(self, obj_id, size):
        self.requests += 1
        self.freq[obj_id] += 1
        if obj_id in self.cache:
            self.hits += 1
            self.bytes_hit += size
            return True
        if size <= self.capacity:
            while self.used + size > self.capacity:
                victim = min(self.cache.keys(), key=lambda k: (self.freq[k], k))
                vsize = self.cache.pop(victim)
                self.used -= vsize
            self.cache[obj_id] = size
            self.used += size
        return False

class SizeAwareCache:
    def __init__(self, capacity_bytes):
        self.capacity = capacity_bytes
        self.scores = {}  
        self.cache = {} 
        self.used = 0
        self.hits = 0
        self.requests = 0
        self.bytes_hit = 0
        self.global_clock = 0.0

    def request(self, obj_id, size):
        self.requests += 1
        if obj_id in self.cache:
            self.hits += 1
            self.bytes_hit += size
            self.scores[obj_id] = self.global_clock + 1.0/size
            return True
        score = self.global_clock + 1.0/size
        if size <= self.capacity:
            while self.used + size > self.capacity:
                victim = min(self.cache.keys(), key=lambda k: (self.scores[k], k))
                self.global_clock = max(self.global_clock, self.scores[victim])
                vsize = self.cache.pop(victim)
                self.scores.pop(victim, None)
                self.used -= vsize
            self.cache[obj_id] = size
            self.scores[obj_id] = score
            self.used += size
        return False

def run_simulator(trace_path, policy_name, capacity_bytes, max_requests=None):
    if policy_name == 'LRU':
        cache = LRUCache(capacity_bytes)
    elif policy_name == 'LFU':
        cache = LFUCache(capacity_bytes)
    elif policy_name == 'SIZE':
        cache = SizeAwareCache(capacity_bytes)
    else:
        raise ValueError("policy unknown")
    with open(trace_path) as f:
        for i, line in enumerate(f):
            if max_requests and i >= max_requests:
                break
            req = json.loads(line)
            cache.request(req['id'], req['size'])
    return {
        'hits': cache.hits,
        'requests': cache.requests,
        'hit_rate': cache.hits / cache.requests,
        'bytes_hit': cache.bytes_hit
    }

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--trace', default='traces/zipf_trace.json1')
    parser.add_argument('--policy', choices=['LRU','LFU','SIZE'], default='LRU')
    parser.add_argument('--capacity', type=int, default=100000) # bytes
    args = parser.parse_args()
    out = run_simulator(args.trace, args.policy, args.capacity)
    print(out)
