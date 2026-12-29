from collections import defaultdict, deque


class Graph:
    def __init__(self) -> None:
        self._graph: defaultdict[str, list[str]] = defaultdict(list)

    def add_edge(self, a: str, b: str) -> None:
        self._graph[a].append(b)


def breadth_first_search(graph: Graph, start: str, target: str) -> list[str] | None:
    queue = deque(start)
    parent: dict[str, str] = {start: start}

    while queue:
        node = queue.popleft()

        if node == target:
            path = [node]
            while node != start:
                node = parent[node]
                path.append(node)
            return path[::-1]
        for neighbour in graph._graph[node]:
            if neighbour not in parent:
                parent[neighbour] = node
                queue.append(neighbour)

    return None


def depth_first_search(graph: Graph, start: str) -> list[str]:
    seen = set()
    order = []

    def visit(node: str) -> None:
        seen.add(node)
        order.append(node)

        for neighbour in graph._graph[node]:
            if neighbour not in seen:
                visit(neighbour)

    visit(start)
    return order
