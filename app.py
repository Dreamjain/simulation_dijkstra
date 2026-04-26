from flask import Flask, render_template, request, jsonify
import heapq
import time
import random

app = Flask(__name__)

V = 50
graph = [[] for _ in range(V)]

# build graph
for i in range(V):
    for _ in range(3):
        j = random.randint(0, V-1)
        if j != i:
            w = random.randint(1, 10)
            graph[i].append((j, w))
            graph[j].append((i, w))


# -------- Optimized Dijkstra --------
def dijkstra(src, dest):
    dist = [float('inf')] * V
    parent = [-1] * V
    dist[src] = 0

    pq = [(0, src)]

    while pq:
        d, u = heapq.heappop(pq)

        if d > dist[u]:
            continue

        for v, w in graph[u]:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                parent[v] = u
                heapq.heappush(pq, (dist[v], v))

    path = []
    cur = dest
    while cur != -1:
        path.append(f"N{cur}")
        cur = parent[cur]
    path.reverse()

    return dist[dest], path


# -------- Basic Dijkstra --------
def dijkstra_basic(src):
    dist = [float('inf')] * V
    visited = [False] * V
    dist[src] = 0

    for _ in range(V):
        u = -1
        for i in range(V):
            if not visited[i] and (u == -1 or dist[i] < dist[u]):
                u = i

        visited[u] = True

        for v, w in graph[u]:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w

    return dist


# -------- Route --------
@app.route('/')
def home():
    return render_template("index.html")


@app.route('/find', methods=['POST'])
def find():
    data = request.json
    src = int(data['src'])
    dest = int(data['dest'])

    runs = 500  # Python doesn't need huge runs

    # optimized timing
    start = time.perf_counter()
    for _ in range(runs):
        dist, path = dijkstra(src, dest)
    opt_time = (time.perf_counter() - start) * 1000

    # basic timing
    start = time.perf_counter()
    for _ in range(runs):
        dijkstra_basic(src)
    basic_time = (time.perf_counter() - start) * 1000

    return jsonify({
        "distance": dist,
        "path": " → ".join(path),
        "optimized_time": opt_time,
        "basic_time": basic_time
    })


if __name__ == '__main__':
    app.run(debug=True)