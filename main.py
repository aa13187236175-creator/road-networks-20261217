import os
from heapq import heapify, heappop, heappush

INF = 1 << 62


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    pos = 1
    answers = []
    for _ in range(nums[0]):
        n, m, s = nums[pos], nums[pos + 1], nums[pos + 2]
        pos += 3
        hubs = nums[pos:pos + s]
        pos += s
        edges_end = pos + 3 * m

        # Flat adjacency via counting sort on the start node.
        deg = [0] * (n + 1)
        i = pos
        while i < edges_end:
            u = nums[i]
            if u != nums[i + 1]:
                deg[u + 1] += 1
            i += 3
        for v in range(n):
            deg[v + 1] += deg[v]
        start = deg
        to = [0] * deg[n]
        weight = [0] * deg[n]
        cursor = deg[:n]
        i = pos
        while i < edges_end:
            u, v, w = nums[i], nums[i + 1], nums[i + 2]
            if u != v:
                j = cursor[u]
                to[j] = v
                weight[j] = w
                cursor[u] = j + 1
            i += 3
        pos = edges_end

        # Multi-source Dijkstra; heap entries pack (distance, node).
        dist = [INF] * n
        heap = []
        for h in hubs:
            dist[h] = 0
            heap.append(h)
        heapify(heap)
        settled = 0
        total = 0
        while heap:
            packed = heappop(heap)
            d = packed >> 13
            u = packed & 8191
            if d != dist[u]:
                continue
            settled += 1
            total += d
            if settled == n:
                break
            for j in range(start[u], start[u + 1]):
                v = to[j]
                nd = d + weight[j]
                if nd < dist[v]:
                    dist[v] = nd
                    heappush(heap, (nd << 13) | v)
        answers.append(f"{settled} {total}")
    return "\n".join(answers) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = next(f for f in os.listdir(in_dir) if f.endswith(".in"))
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as f:
        f.write(solve(data))


if __name__ == "__main__":
    main()
