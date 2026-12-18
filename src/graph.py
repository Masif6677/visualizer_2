"""Построение графа зависимостей и обход BFS с рекурсией."""

from pathlib import Path
from typing import Callable, Dict, List, Set, Tuple

START_DEPTH = 0
EDGE_SEP = ':'
EMPTY_LEN = 0


def load_test_repo(path: str) -> Dict[str, List[str]]:
    """Загружает тестовый граф формата A: B, C из файла."""
    file_path = Path(path)
    if not file_path.is_file():
        raise FileNotFoundError(f'Тестовый файл не найден: {path}')
    graph: Dict[str, List[str]] = {}
    for line in file_path.read_text(encoding='utf-8').splitlines():
        clean = line.strip()
        if not clean or clean.startswith('#'):
            continue
        if EDGE_SEP not in clean:
            raise ValueError(f'Неверный формат строки: {clean}')
        node, raw_deps = clean.split(EDGE_SEP, 1)
        deps = [d.strip() for d in raw_deps.split(',') if d.strip()]
        graph[node.strip()] = deps
    return graph


def bfs_recursive(
    frontier: List[Tuple[str, int]],
    visited: Set[str],
    edges: Dict[str, List[str]],
    get_neighbors: Callable[[str], List[str]],
    max_depth: int,
) -> None:
    """Рекурсивный обход BFS с учетом глубины и циклов."""
    if len(frontier) == EMPTY_LEN:
        return
    next_frontier: List[Tuple[str, int]] = []
    for node, depth in frontier:
        if depth >= max_depth:
            edges.setdefault(node, [])
            continue
        neighbors = get_neighbors(node)
        edges[node] = neighbors
        for nxt in neighbors:
            if nxt not in visited:
                visited.add(nxt)
                next_frontier.append((nxt, depth + 1))
    bfs_recursive(next_frontier, visited, edges, get_neighbors, max_depth)


def build_dependency_graph(
    root: str,
    get_neighbors: Callable[[str], List[str]],
    max_depth: int,
) -> Dict[str, List[str]]:
    """Строит граф прямых и транзитивных зависимостей."""
    visited: Set[str] = {root}
    edges: Dict[str, List[str]] = {}
    bfs_recursive(
        [(root, START_DEPTH)], visited, edges, get_neighbors, max_depth
    )
    return edges


def invert_graph(graph: Dict[str, List[str]]) -> Dict[str, List[str]]:
    """Строит обратный граф для поиска обратных зависимостей."""
    reversed_graph: Dict[str, List[str]] = {}
    for src, targets in graph.items():
        reversed_graph.setdefault(src, [])
        for dst in targets:
            reversed_graph.setdefault(dst, []).append(src)
    return reversed_graph


def find_reverse_deps(
    target: str,
    full_graph: Dict[str, List[str]],
    max_depth: int,
) -> Dict[str, List[str]]:
    """Находит пакеты, зависящие от target, через рекурсивный BFS."""
    inv = invert_graph(full_graph)
    return build_dependency_graph(
        target,
        lambda node: inv.get(node, []),
        max_depth,
    )
