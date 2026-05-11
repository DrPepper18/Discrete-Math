# Матрица смежности
size = 4
matrix = [[0] * size for _ in range(size)]

edges = [(0, 1), (0, 2), (1, 2), (2, 0), (2, 3)]
for u, v in edges:
    matrix[u][v] = 1


# Матрица инцидентности
edges = [(0, 1), (0, 2), (1, 2), (2, 0), (2, 3)]

num_vertices = 4
num_edges = len(edges)

incidence_matrix = [[0] * num_edges for _ in range(num_vertices)]

for edge_idx, (u, v) in enumerate(edges):
    incidence_matrix[u][edge_idx] = -1
    incidence_matrix[v][edge_idx] = 1

for row in incidence_matrix:
    print(row)


# Список смежности
adj_list = {i: [] for i in range(size)}

for u, v in edges:
    adj_list[u].append(v)


# Список дуг
edge_list = [(0, 1), (0, 2), (1, 2), (2, 0), (2, 3)]


ADJACENCY_MATRIX = 1
INCIDENCE_MATRIX = 2
ADJACENCY_LIST = 3
EDGE_LIST = 0
ORDERED_EDGE_LIST = 4


def get_outgoing_edges(graph, v_node, gtype=ADJACENCY_MATRIX):
    ans = []

    if gtype == ADJACENCY_MATRIX:
        for target_node, connected in enumerate(graph[v_node]):
            if connected != 0:
                ans.append((v_node, target_node))

    elif gtype == INCIDENCE_MATRIX:
        num_vertices = len(graph)
        num_edges = len(graph[0]) if num_vertices > 0 else 0

        for e_idx in range(num_edges):
            if graph[v_node][e_idx] == -1:
                for potential_target in range(num_vertices):
                    if graph[potential_target][e_idx] == 1:
                        ans.append((v_node, potential_target))
                        break

    elif gtype == ADJACENCY_LIST:
        if v_node in graph:
            for target_node in graph[v_node]:
                ans.append((v_node, target_node))

    elif gtype in (EDGE_LIST, ORDERED_EDGE_LIST):
        for u, v in graph:
            if u == v_node:
                ans.append((u, v))

    return ans


ADJACENCY_MATRIX = 1
INCIDENCE_MATRIX = 2
ADJACENCY_LIST = 3
EDGE_LIST = 0


def convert_graph(graph, from_type, to_type):
    edges = []
    nodes_count = 0

    if from_type == EDGE_LIST:
        edges = graph
        if edges:
            nodes_count = max(max(u, v) for u, v in edges) + 1

    elif from_type == ADJACENCY_MATRIX:
        nodes_count = len(graph)
        for i in range(nodes_count):
            for j in range(nodes_count):
                if graph[i][j] != 0:
                    edges.append((i, j))

    elif from_type == ADJACENCY_LIST:
        nodes_count = len(graph)
        for u, neighbors in graph.items():
            for v in neighbors:
                edges.append((u, v))

    elif from_type == INCIDENCE_MATRIX:
        nodes_count = len(graph)
        num_edges = len(graph[0]) if nodes_count > 0 else 0
        for e_idx in range(num_edges):
            u, v = -1, -1
            for v_idx in range(nodes_count):
                if graph[v_idx][e_idx] == -1: u = v_idx
                if graph[v_idx][e_idx] == 1: v = v_idx
            if u != -1 and v != -1:
                edges.append((u, v))

    if to_type == EDGE_LIST:
        return edges

    if to_type == ADJACENCY_MATRIX:
        matrix = [[0] * nodes_count for _ in range(nodes_count)]
        for u, v in edges:
            matrix[u][v] = 1
        return matrix

    if to_type == ADJACENCY_LIST:
        adj_list = {i: [] for i in range(nodes_count)}
        for u, v in edges:
            adj_list[u].append(v)
        return adj_list

    if to_type == INCIDENCE_MATRIX:
        inc_matrix = [[0] * len(edges) for _ in range(nodes_count)]
        for e_idx, (u, v) in enumerate(edges):
            inc_matrix[u][e_idx] = -1
            inc_matrix[v][e_idx] = 1
        return inc_matrix

    return None
