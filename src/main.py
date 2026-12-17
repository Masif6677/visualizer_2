"""Точка входа CLI (Этап 5: Mermaid, PNG и ASCII-дерево)."""

import sys
from typing import Dict, List, Optional

from src.config import AppConfig, parse_config
from src.graph import (
    build_dependency_graph,
    find_reverse_deps,
    load_test_repo,
)
from src.maven import get_direct_deps
from src.visualizer import format_ascii_tree, save_mermaid_png, to_mermaid

EXIT_OK = 0
EXIT_ERR = 1


def _resolve_graph(cfg: AppConfig) -> tuple[str, Dict[str, List[str]]]:
    """Строит граф зависимостей в тестовом или реальном режиме."""
    if cfg.test_mode:
        repo = load_test_repo(cfg.repo)
        if cfg.reverse:
            return cfg.package, find_reverse_deps(
                cfg.package, repo, cfg.max_depth
            )
        return cfg.package, build_dependency_graph(
            cfg.package, lambda n: repo.get(n, []), cfg.max_depth
        )
    root = f'{cfg.package}:{cfg.version}'
    def fetcher(pkg: str) -> List[str]:
        parts = pkg.split(':')
        ver = parts[2] if len(parts) > 2 else cfg.version
        name = f'{parts[0]}:{parts[1]}' if len(parts) >= 2 else pkg
        return get_direct_deps(cfg.repo, name, ver)
    return root, build_dependency_graph(root, fetcher, cfg.max_depth)


def main(argv: Optional[List[str]] = None) -> int:
    """Запускает анализ и визуализацию графа зависимостей."""
    try:
        cfg = parse_config(argv)
        root, graph = _resolve_graph(cfg)
        mermaid = to_mermaid(graph)
        print(mermaid)
        if cfg.ascii_tree:
            for line in format_ascii_tree(root, graph):
                print(line)
        save_mermaid_png(mermaid, cfg.output)
        print(f'Изображение сохранено: {cfg.output}')
    except (ValueError, RuntimeError, FileNotFoundError) as err:
        print(f'Ошибка: {err}')
        return EXIT_ERR
    return EXIT_OK


if __name__ == '__main__':
    sys.exit(main())
