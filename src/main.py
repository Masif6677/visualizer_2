"""Точка входа CLI (Этап 2: прямые зависимости Maven)."""

import sys
from typing import List, Optional

from src.config import parse_config
from src.maven import get_direct_deps

EXIT_OK = 0
EXIT_ERR = 1


def main(argv: Optional[List[str]] = None) -> int:
    """Загружает и выводит прямые зависимости Maven-пакета."""
    try:
        cfg = parse_config(argv)
        deps = get_direct_deps(cfg.repo, cfg.package, cfg.version)
    except (ValueError, RuntimeError) as err:
        print(f'Ошибка: {err}')
        return EXIT_ERR
    for dep in deps:
        print(dep)
    return EXIT_OK


if __name__ == '__main__':
    sys.exit(main())
