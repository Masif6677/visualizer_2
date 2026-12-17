"""Точка входа CLI (Этап 3: транзитивный граф BFS с рекурсией)."""

import sys
from typing import List, Optional

from src.config import parse_config
from src.graph import build_dependency_graph, load_test_repo
from src.maven import get_direct_deps

EXIT_OK = 0
EXIT_ERR = 1


def _resolve_graph(cfg):
    """Строит граф в тестовом или реальном режиме Maven."""
    if cfg.test_mode:
        repo = load_test_repo(cfg.repo)
        return build_dependency_graph(
            cfg.package, lambda node: repo.get(node, []), cfg.max_depth
        )
    def fetcher(pkg: str) -> List[str]:
        parts = pkg.split(':')
        ver = parts[2] if len(parts) > 2 else cfg.version
        name = f'{parts[0]}:{parts[1]}' if len(parts) >= 2 else pkg
        return get_direct_deps(cfg.repo, name, ver)
    root = f'{cfg.package}:{cfg.version}'
    return build_dependency_graph(root, fetcher, cfg.max_depth)


def main(argv: Optional[List[str]] = None) -> int:
    """Выводит построенный граф зависимостей."""
    try:
        cfg = parse_config(argv)
        graph = _resolve_graph(cfg)
    except (ValueError, RuntimeError, FileNotFoundError) as err:
        print(f'Ошибка: {err}')
        return EXIT_ERR
    for node, deps in graph.items():
        print(f'{node} -> {deps}')
    return EXIT_OK


if __name__ == '__main__':
    sys.exit(main())
