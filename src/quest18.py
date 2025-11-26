"""
Quest 18
"""


import collections


def read_input(input_path):
    plants = collections.defaultdict(int)
    plants[0] = 1
    graph = collections.defaultdict(list)
    with open(input_path, 'r') as infile:
        lines = [line.strip() for line in infile if line.strip()]

    line_no = 0
    curr_plant = None
    for line in lines:
        if line.startswith('Plant'):
            tokens = line.split()
            curr_plant = int(tokens[1])
            plant_thickness = int(tokens[-1][:-1])
            plants[curr_plant] = plant_thickness
        elif line.startswith('- free'):
            graph[0].append((curr_plant, 1))
        elif line.startswith('- branch'):
            tokens = line.split()
            v = int(tokens[4])
            w = int(tokens[-1])
            graph[v].append((curr_plant, w))
    return plants, graph


def toposort(graph):
    indegree = collections.defaultdict(int)
    all_nodes = set()
    for u in graph:
        all_nodes.add(u)
        for v, _ in graph[u]:
            indegree[v] += 1
            all_nodes.add(v)

    topo = []
    queue = collections.deque(u for u in all_nodes if indegree[u] == 0)
    while queue:
        u = queue.popleft()
        topo.append(u)
        for v, _ in graph[u]:
            indegree[v] -= 1
            if indegree[v] == 0:
                queue.append(v)
    return topo


def solve1(input_path):
    energy, graph = read_input(input_path)
    brightness = collections.defaultdict(int)
    # Make root glowing
    brightness[0] = energy[0]
    # Topo sort
    topo = toposort(graph)
    for u in topo:
        # Apply energy from u to all vs if u is glowing
        if brightness[u] >= energy[u]:
            for v, thickness in graph[u]:
                transfer = brightness[u] * thickness
                brightness[v] += transfer
    last_plant = topo[-1]
    return brightness[last_plant]


def test_solve1():
    assert solve1('data/quest18_test1.txt') == 774


def main():
    import pyperclip
    soln = solve1('data/everybody_codes_e2025_q18_p1.txt')
    print('Solution 1 is', soln)
    pyperclip.copy(soln)


if __name__ == '__main__':
    main()
