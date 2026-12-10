import os
from heapq import heappush, heappop

INF = float("inf")

def main():
    files = os.listdir("/input")
    name = files[0]
    data = open("/input/" + name, "rb").read().split()
    nums = list(map(int, data))
    n = nums[0]
    m = nums[1]
    q = nums[2]
    adj = [[] for _ in range(n)]
    p = 3
    for _ in range(m):
        u = nums[p]
        v = nums[p + 1]
        w = nums[p + 2]
        p += 3
        adj[u].append((v, w))
    by_src = {}
    for qi in range(q):
        s = nums[p]
        t = nums[p + 1]
        p += 2
        lst = by_src.get(s)
        if lst is None:
            by_src[s] = [(qi, t)]
        else:
            lst.append((qi, t))
    ans = [0] * q
    push = heappush
    pop = heappop
    for s, qlist in by_src.items():
        targets = {}
        for qi, t in qlist:
            if t == s:
                ans[qi] = 0
            else:
                l = targets.get(t)
                if l is None:
                    targets[t] = [qi]
                else:
                    l.append(qi)
        if not targets:
            continue
        pending = set(targets)
        remaining = len(targets)
        dist = [INF] * n
        dist[s] = 0
        heap = [(0, s)]
        while heap and remaining:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            if u in pending:
                pending.discard(u)
                for qi in targets[u]:
                    ans[qi] = d
                remaining -= 1
                if remaining == 0:
                    break
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd, v))
        for t in pending:
            for qi in targets[t]:
                ans[qi] = -1
    stem = name.rsplit(".", 1)[0]
    with open("/output/" + stem + ".out", "w") as f:
        f.write("\n".join(map(str, ans)))
        f.write("\n")

main()
