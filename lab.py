"""
Lab 2 template
"""


def read_dot_file(filename: str) -> list[tuple[int, int]]:
    """
    :param str filename: path to file
    :returns list[tuple[int, int]]: list of edges of the ghaph
    """
    with open(filename, "r", encoding="utf-8") as f:
        vertices: list[tuple[int, int]] = []

        for line in f:
            line = line.strip().removesuffix(";")
            start = int(line.split(" -> ")[0])
            end = int(line.split(" -> ")[1])
            vertices.append((start, end))

        return vertices


def read_incidence_matrix(filename: str) -> list[list[int]]:
    """
    :param str filename: path to file
    :returns list[list[int]]: the incidence matrix of a given graph
    """
    edges = []
    vertices = set()

    edges = read_dot_file(filename)
    vertices = {vertex for edge in edges for vertex in edge}
    vertices = sorted(vertices)
    matrix = []

    for _ in range(len(vertices)):
        matrix.append([0] * len(edges))

    for idx, edge in enumerate(edges):
        start, end = edge
        matrix[vertices.index(start)][idx] -= 1
        matrix[vertices.index(end)][idx] += 1

    return matrix


def read_adjacency_matrix(filename: str) -> list[list[int]]:
    """
    :param str filename: path to file
    :returns list[list[int]]: the adjacency matrix of a given graph
    """

    edges = read_dot_file(filename)
    vertices = {vertex for edge in edges for vertex in edge}

    matrix = [[0 * len(vertices)] for _ in vertices]

    for v1, v2 in edges:
        matrix[v1][v2] += 1

    return matrix


def read_adjacency_dict(filename: str) -> dict[int, list[int]]:
    """
    :param str filename: path to file
    :returns dict[int, list[int]]: the adjacency dict of a given graph
    """
    d = {}

    for start, end in read_dot_file(filename):
        d.setdefault(start, [])
        d.setdefault(end, [])

        d[start].append(end)

    return d


def iterative_adjacency_dict_dfs(graph: dict[int, list[int]], start: int) -> list[int]:
    """
    :param dict[int, list[int]] graph: the adjacency list of a given graph
    :param int start: start vertex of search
    :returns list[int]: the dfs traversal of the graph
    >>> iterative_adjacency_dict_dfs({0: [1, 2], 1: [0, 2], 2: [0, 1]}, 0)
    [0, 1, 2]
    >>> iterative_adjacency_dict_dfs({0: [1, 2], 1: [0, 2, 3], 2: [0, 1], 3: []}, 0)
    [0, 1, 2, 3]
    """
    stack = [start]
    traversal = [start]

    graph = {vertex: sorted(v_edges) for vertex, v_edges in graph.items()}
    while len(stack) > 0:
        for vertex in graph[stack[-1]]:
            if vertex not in traversal:
                traversal.append(vertex)
                stack.append(vertex)
                continue
        stack.pop()


def iterative_adjacency_matrix_dfs(graph: list[list[int]], start: int) -> list[int]:
    """
    :param list[list[int]] graph: the adjacency matrix of a given graph
    :param int start: start vertex of search
    :returns list[int]: the dfs traversal of the graph
    >>> iterative_adjacency_matrix_dfs([[0, 1, 1], [1, 0, 1], [1, 1, 0]], 0)
    [0, 1, 2]
    >>> iterative_adjacency_matrix_dfs([[0, 1, 1, 0], [1, 0, 1, 1], [1, 1, 0, 0], [0, 0, 0, 0]], 0)
    [0, 1, 2, 3]
    """
    result = []
    stack = []
    stack.append(start)
    while stack:
        vertex = stack.pop()
        if vertex not in result:
            result.append(vertex)
            for i, val in reversed(list(enumerate(graph[vertex]))):
                if val == 1 and i not in result:
                    stack.append(i)
    return result


# def recursive_adjacency_dict_dfs(graph: dict[int, list[int]], start: int) -> list[int]:
#     """
#     :param dict[int, list[int]] graph: the adjacency list of a given graph
#     :param int start: start vertex of search
#     :returns list[int]: the dfs traversal of the graph
#     >>> recursive_adjacency_dict_dfs({0: [1, 2], 1: [0, 2], 2: [0, 1]}, 0)
#     [0, 1, 2]
#     >>> recursive_adjacency_dict_dfs({0: [1, 2], 1: [0, 2, 3], 2: [0, 1], 3: []}, 0)
#     [0, 1, 2, 3]
#     """
#     pass


def recursive_adjacency_matrix_dfs(graph: list[list[int]], start: int) -> list[int]:
    """
    :param list[list[int]] graph: the adjacency matrix of a given graph
    :param int start: start vertex of search
    :returns list[int]: the dfs traversal of the graph
    >>> recursive_adjacency_matrix_dfs([[0, 1, 1], [1, 0, 1], [1, 1, 0]], 0)
    [0, 1, 2]
    >>> recursive_adjacency_matrix_dfs([[0, 1, 1, 0], [1, 0, 1, 1], [1, 1, 0, 0], [0, 0, 0, 0]], 0)
    [0, 1, 2, 3]
    """
    result = []

    def dfs(start):
        result.append(start)
        for i, value in enumerate(graph[start]):
            if value == 1 and i not in result:
                dfs(i)

    dfs(start)
    return result


# def iterative_adjacency_dict_bfs(graph: dict[int, list[int]], start: int) -> list[int]:
#     """
#     :param dict[int, list[int]] graph: the adjacency list of a given graph
#     :param int start: start vertex of search
#     :returns list[int]: the bfs traversal of the graph
#     >>> iterative_adjacency_dict_bfs({0: [1, 2], 1: [0, 2], 2: [0, 1]}, 0)
#     [0, 1, 2]
#     >>> iterative_adjacency_dict_bfs({0: [1, 2], 1: [0, 2, 3], 2: [0, 1], 3: []}, 0)
#     [0, 1, 2, 3]
#     """
#     pass


def iterative_adjacency_matrix_bfs(graph: list[list[int]], start: int) -> list[int]:
    """
    :param list[list[int]] graph: the adjacency matrix of a given graph
    :param int start: start vertex of search
    :returns list[int]: the bfs traversal of the graph
    >>> iterative_adjacency_matrix_bfs([[0, 1, 1], [1, 0, 1], [1, 1, 0]], 0)
    [0, 1, 2]
    >>> iterative_adjacency_matrix_bfs([[0, 1, 1, 0], [1, 0, 1, 1], [1, 1, 0, 0], [0, 0, 0, 0]], 0)
    [0, 1, 2, 3]
    """
    result = []
    queue = []
    queue.append(start)
    while queue:
        vertex = queue.pop(0)
        if vertex not in result:
            result.append(vertex)
            for i, val in enumerate(graph[vertex]):
                if val == 1 and i not in result:
                    queue.append(i)
    return result


def adjacency_matrix_eccentricity(graph, start):
    result = {start: 0}
    queue = []
    queue.append(start)
    while queue:
        vertex = queue.pop(0)
        for i, val in enumerate(graph[vertex]):
            if val == 1 and i not in result:
                result[i] = result[vertex] + 1
                queue.append(i)
    return max(result.values())


def adjacency_matrix_radius(graph: list[list[int]]) -> int:
    """
    :param list[list[int]] graph: the adjacency matrix of a given graph
    :returns int: the radius of the graph
    >>> adjacency_matrix_radius([[0, 1, 1], [1, 0, 1], [1, 1, 0]])
    1
    >>> adjacency_matrix_radius([[0, 1, 1, 0], [1, 0, 1, 1], [1, 1, 0, 0], [0, 1, 0, 0]])
    1
    """
    ex = []
    for i in range(len(graph)):
        ex.append(adjacency_matrix_eccentricity(graph, i))
    return min(ex)


# def adjacency_dict_radius(graph: dict[int, list[int]]) -> int:
#     """
#     :param dict[int, list[int]] graph: the adjacency list of a given graph
#     :returns int: the radius of the graph
#     >>> adjacency_dict_radius({0: [1, 2], 1: [0, 2], 2: [0, 1]})
#     1
#     >>> adjacency_dict_radius({0: [1, 2], 1: [0, 2, 3], 2: [0, 1], 3: [1]})
#     1
#     """
#     pass


if __name__ == "__main__":
    import doctest

    doctest.testmod()
