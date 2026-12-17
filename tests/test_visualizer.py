"""Модульные тесты для визуализатора графа зависимостей."""

import unittest

from src.graph import build_dependency_graph, find_reverse_deps
from src.visualizer import format_ascii_tree, to_mermaid


class TestDependencyGraph(unittest.TestCase):
    """Проверяет BFS, циклы, обратные зависимости и Mermaid."""

    def setUp(self) -> None:
        self.repo = {
            'A': ['B', 'C'],
            'B': ['D'],
            'C': ['A'],
            'D': [],
        }

    def test_bfs_with_cycle_and_depth(self) -> None:
        """Проверяет ограничение глубины и защиту от циклов."""
        graph = build_dependency_graph(
            'A', lambda n: self.repo.get(n, []), 2
        )
        self.assertIn('B', graph['A'])
        self.assertIn('C', graph['A'])
        self.assertEqual(graph['B'], ['D'])

    def test_reverse_deps(self) -> None:
        """Проверяет поиск обратных зависимостей."""
        rev = find_reverse_deps('D', self.repo, 2)
        self.assertEqual(rev['D'], ['B'])
        self.assertEqual(rev['B'], ['A'])

    def test_mermaid_and_ascii(self) -> None:
        """Проверяет генерацию Mermaid и ASCII-дерева."""
        graph = build_dependency_graph(
            'A', lambda n: self.repo.get(n, []), 2
        )
        self.assertIn('graph TD', to_mermaid(graph))
        tree = format_ascii_tree('A', graph)
        self.assertEqual(tree[0], 'A')


if __name__ == '__main__':
    unittest.main()
