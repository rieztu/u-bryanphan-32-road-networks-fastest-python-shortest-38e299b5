import sys
from heapq import heapify, heappop, heappush

INF = 1 << 62


def solve() -> None:
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    nums = list(map(int, data))
    n_nums = len(nums)
    pos = 1
    t = nums[0]
    out = []
    append_out = out.append

    for _ in range(t):
        if pos + 2 >= n_nums:
            break
        n = nums[pos]
        m = nums[pos + 1]
        s = nums[pos + 2]
        pos += 3

        hubs = nums[pos:pos + s]
        pos += s

        adj = [[] for _ in range(n)]
        end = pos + 3 * m
        # Inputs are guaranteed valid: 0 <= u, v < n and w >= 0.
        edges = iter(nums[pos:end])
        pos = end
        for u, v, w in zip(edges, edges, edges):
            adj[u].append((v, w))

        dist = [INF] * n
        heap = []
        for h in hubs:
            if 0 <= h < n and dist[h]:
                dist[h] = 0
                heap.append((0, h))
        heapify(heap)

        push = heappush
        pop = heappop
        while heap:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd, v))

        unreachable = dist.count(INF)
        total = sum(dist) - INF * unreachable
        append_out(f"{n - unreachable} {total}")

    if out:
        sys.stdout.write("\n".join(out))
        sys.stdout.write("\n")


if __name__ == "__main__":
    solve()
