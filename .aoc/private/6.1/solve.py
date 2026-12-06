"""AoC 2026 day 6 part 1: find the centre light of a square grid graph."""
import sys
from collections import defaultdict, deque


def parse(text):
    adj = defaultdict(set)
    for line in text.split("\n"):
        line = line.strip()
        if not line:
            continue
        a, rest = line.split("-", 1)
        a = int(a)
        adj[a]  # ensure present even with empty list
        for b in rest.split(","):
            if b.strip():
                b = int(b)
                adj[a].add(b)
                adj[b].add(a)
    return adj


def bfs(adj, start):
    dist = {start: 0}
    q = deque([start])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if v not in dist:
                dist[v] = dist[u] + 1
                q.append(v)
    return dist


def solve(text):
    adj = parse(text)
    n_nodes = len(adj)
    side = round(n_nodes ** 0.5)
    assert side * side == n_nodes, f"{n_nodes} nodes is not a square"
    assert side % 2 == 1, "even side: no single middle light"
    corners = [u for u, vs in adj.items() if len(vs) == 2]
    assert len(corners) == 4, corners
    dists = [bfs(adj, c) for c in corners]
    half = side - 1  # centre is (side-1)/2 + (side-1)/2 steps from each corner
    centre = [u for u in adj if all(d[u] == half for d in dists)]
    assert len(centre) == 1, centre
    return centre[0]


if __name__ == "__main__":
    print(solve(open(sys.argv[1]).read()))
