"""Точка входа CLI (Этап 4: обратные зависимости)."""

import sys
from typing import List, Optional

from src.config import parse_config
from src.graph import (
    build_dependency_graph,
    find_reverse_deps,
    load_test_repo,
)

EXIT_OK = 0
EXIT_ERR = 1


def main(argv: Optional[List[str]] = None) -> int:
    """Выводит прямой или обратный граф зависимостей."""
    try:
        cfg = parse_config(argv)
        repo = load_test_repo(cfg.repo)
        if cfg.reverse:
            graph = find_reverse_deps(cfg.package, repo, cfg.max_depth)
        else:
            graph = build_dependency_graph(
                cfg.package, lambda n: repo.get(n, []), cfg.max_depth
            )
    except (ValueError, RuntimeError, FileNotFoundError) as err:
        print(f'Ошибка: {err}')
        return EXIT_ERR
    for node, deps in graph.items():
        print(f'{node} -> {deps}')
    return EXIT_OK


if __name__ == '__main__':
    sys.exit(main())
