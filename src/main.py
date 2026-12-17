"""Точка входа CLI (Этап 1: конфигурация)."""

import sys
from typing import List, Optional

from src.config import parse_config, print_config

EXIT_OK = 0
EXIT_ERR = 1


def main(argv: Optional[List[str]] = None) -> int:
    """Запускает приложение и выводит параметры ключ-значение."""
    try:
        cfg = parse_config(argv)
    except (SystemExit, ValueError) as err:
        if isinstance(err, ValueError):
            print(f'Ошибка параметра: {err}')
            return EXIT_ERR
        return err.code if isinstance(err.code, int) else EXIT_ERR
    print_config(cfg)
    return EXIT_OK


if __name__ == '__main__':
    sys.exit(main())
