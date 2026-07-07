import random
from collections import defaultdict

with open("source.txt") as f:
    fragments = [line.strip() for line in f if line.strip().isdigit()]

out_degree = defaultdict(int)
in_degree = defaultdict(int)
for frag in fragments:
    out_degree[frag[:2]] += 1
    in_degree[frag[-2:]] += 1
all_nodes = set(out_degree) | set(in_degree)
unbalanced = {n: out_degree[n] - in_degree[n] for n in all_nodes if out_degree[n] != in_degree[n]}
print(f"незбалансованих: {len(unbalanced)}")

parent = {n: n for n in all_nodes}

def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x

def union(x, y):
    parent[find(x)] = find(y)

for frag in fragments:
    union(frag[:2], frag[-2:])

components = defaultdict(list)
for frag in fragments:
    components[find(frag[:2])].append(frag)

print(f"компонент: {len(components)}")
main_fragments = max(components.values(), key=len)
print(f"головна компонента: {len(main_fragments)} фрагментів")


def hierholzer(graph, start):
    stack = [start]
    path = []
    while stack:
        v = stack[-1]
        edge = next((e for e in graph[v] if not e[2]), None)
        if edge:
            edge[2] = True
            stack.append(edge[1])
        else:
            path.append(stack.pop())
    return path[::-1]

sources = [n for n, d in unbalanced.items() if d > 0]
best_result = []

for attempt in range(3000):
    graph = defaultdict(list)
    for frag in main_fragments:
        graph[frag[:2]].append([frag, frag[-2:], False])

    for node in graph:
        random.shuffle(graph[node])

    start = random.choice(sources)
    path_nodes = hierholzer(graph, start)

    result = []
    for i in range(len(path_nodes) - 1):
        u, v = path_nodes[i], path_nodes[i + 1]
        for edge in graph[u]:
            if edge[1] == v and edge[2]:
                result.append(edge[0])
                edge[2] = False
                break

    if len(result) > len(best_result):
        best_result = result
        print(f"  спроба {attempt}: {len(best_result)} фрагментів")

chain = best_result[0][:2]
for frag in best_result:
    chain += frag[2:]
print(f"\nнайкращий результат: {len(best_result)} з {len(fragments)}")
print(f"ланцюжок:\n{chain}")
