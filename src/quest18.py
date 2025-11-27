"""
Quest 18
"""


import collections


def read_input1(input_path):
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
    energy, graph = read_input1(input_path)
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


def read_input2(input_path):
    plants = collections.defaultdict(int)
    plants[0] = 1
    graph = collections.defaultdict(list)
    experiments = []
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
        elif line.startswith('0') or line.startswith('1'):
            # Experiment line
            exp = tuple(int(n) for n in line.split())
            experiments.append(exp)

    return plants, graph, tuple(experiments)


def solve2(input_path):
    energy, graph, experiments = read_input2(input_path)
    # Topo sort
    topo = toposort(graph)

    soln = 0
    for exp in experiments:
        # Set all edges from root
        graph[0] = list()
        for i, e in enumerate(exp, start=1):
            graph[0].append((i, e))
        # Run experiment
        brightness = collections.defaultdict(int)
        # Make root glowing
        brightness[0] = energy[0]
        for u in topo:
            # Apply energy from u to all vs if u is glowing
            if brightness[u] >= energy[u]:
                for v, thickness in graph[u]:
                    transfer = brightness[u] * thickness
                    brightness[v] += transfer
        last_plant = topo[-1]
        if brightness[last_plant] >= energy[last_plant]:
            soln += brightness[last_plant]

    return soln


def test_solve2():
    assert solve2('data/quest18_test2.txt') == 324


def solve3(input_path):
    energy, graph, dragonducks = read_input2(input_path)
    # Topo sort
    topo = toposort(graph)
    N = len(dragonducks[0])
    max_brightness = 0
    all_brightnesses = dict()
    limit = 1 << N
    for n in range(limit):
        # Set all edges from root
        graph[0] = list()
        for bit in range(N):
            i = bit + 1
            e = 0
            mask = 1 << bit
            if n & mask:
                e = 1
            graph[0].append((i, e))

        # Run experiment
        brightness = collections.defaultdict(int)
        # Make root glowing
        brightness[0] = energy[0]
        for u in topo:
            # Apply energy from u to all vs if u is glowing
            if brightness[u] >= energy[u]:
                for v, thickness in graph[u]:
                    transfer = brightness[u] * thickness
                    brightness[v] += transfer
        last_plant = topo[-1]
        if brightness[last_plant] >= energy[last_plant]:
            max_brightness = max(max_brightness, brightness[last_plant])
            all_brightnesses[n] = brightness[last_plant]

    soln = 0
    for dd in dragonducks:
        s = (''.join(str(b) for b in dd))[::-1]
        n = int(s, 2)
        if n in all_brightnesses:
            soln += (max_brightness - all_brightnesses[n])
    return soln


def test_solve3():
    assert solve3('data/quest18_test3.txt') == 946


def solve3a(input_path):
    """How annoying!  Part 3 does not seem solvable with a general solution.
    Instead, it requires the observation that some of the free branches
    input only negative values, others only positive values.  So the max
    brightness is achieved by turning off those that input only negative
    values.
    """
    energy, graph, dragonducks = read_input2(input_path)
    # Topo sort
    topo = toposort(graph)

    max_config = []
    for n, _ in enumerate(dragonducks[0], start=1):
        if any(t[1] < 0 for t in graph[n]):
            max_config.append(0)
        else:
            max_config.append(1)

    def run_config(cfg):
        graph[0] = []
        for i, e in enumerate(cfg, start=1):
            graph[0].append((i, e))

        brightness = collections.defaultdict(int)
        # Make root glowing
        brightness[0] = energy[0]
        for u in topo:
            # Apply energy from u to all vs if u is glowing
            if brightness[u] >= energy[u]:
                for v, thickness in graph[u]:
                    transfer = brightness[u] * thickness
                    brightness[v] += transfer
        last_plant = topo[-1]
        if brightness[last_plant] >= energy[last_plant]:
            return brightness[last_plant]

    max_brightness = run_config(max_config)

    soln = 0
    for cfg in dragonducks:
        b = run_config(cfg)
        if b:
            soln += (max_brightness - b)
    return soln


def main():
    import pyperclip
    soln = solve1('data/everybody_codes_e2025_q18_p1.txt')
    print('Solution 1 is', soln)
    soln = solve2('data/everybody_codes_e2025_q18_p2.txt')
    print('Solution 2 is', soln)
    soln = solve3a('data/everybody_codes_e2025_q18_p3.txt')
    # soln = solve3a('data/quest18_test3.txt')
    print('Solution 3 is', soln)
    pyperclip.copy(soln)


if __name__ == '__main__':
    main()
