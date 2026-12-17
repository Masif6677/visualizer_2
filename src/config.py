"""Разбор и валидация параметров командной строки."""

import argparse
from dataclasses import dataclass
from typing import List, Optional

DEFAULT_OUTPUT = 'graph.png'
DEFAULT_DEPTH = 3
MIN_DEPTH = 0


@dataclass
class AppConfig:
    """Конфигурация запуска визуализатора зависимостей."""

    package: str
    repo: str
    test_mode: bool
    version: str
    output: str
    ascii_tree: bool
    max_depth: int
    reverse: bool = False


def build_parser() -> argparse.ArgumentParser:
    """Создает парсер аргументов командной строки."""
    parser = argparse.ArgumentParser(
        description='Визуализатор графа зависимостей Maven (Вариант 18).'
    )
    parser.add_argument('--package', required=True, help='Имя пакета.')
    parser.add_argument('--repo', required=True, help='URL или файл.')
    parser.add_argument(
        '--test-mode', action='store_true', help='Тестовый режим.'
    )
    parser.add_argument('--version', required=True, help='Версия пакета.')
    parser.add_argument(
        '--output', default=DEFAULT_OUTPUT, help='Имя файла графа.'
    )
    parser.add_argument(
        '--ascii-tree', action='store_true', help='Вывод ASCII-дерева.'
    )
    parser.add_argument(
        '--max-depth', type=int, default=DEFAULT_DEPTH,
        help='Максимальная глубина анализа.'
    )
    parser.add_argument(
        '--reverse', action='store_true',
        help='Режим вывода обратных зависимостей.'
    )
    return parser


def validate_config(cfg: AppConfig) -> None:
    """Проверяет корректность значений параметров конфигурации."""
    if not cfg.package.strip():
        raise ValueError('Имя пакета не может быть пустым.')
    if not cfg.repo.strip():
        raise ValueError('URL/путь репозитория не может быть пустым.')
    if not cfg.version.strip():
        raise ValueError('Версия пакета не может быть пустой.')
    if cfg.max_depth < MIN_DEPTH:
        raise ValueError('Глубина анализа не может быть отрицательной.')


def parse_config(argv: Optional[List[str]] = None) -> AppConfig:
    """Разбирает аргументы и возвращает проверенный AppConfig."""
    args = build_parser().parse_args(argv)
    cfg = AppConfig(
        package=args.package,
        repo=args.repo,
        test_mode=args.test_mode,
        version=args.version,
        output=args.output,
        ascii_tree=args.ascii_tree,
        max_depth=args.max_depth,
        reverse=args.reverse,
    )
    validate_config(cfg)
    return cfg


def print_config(cfg: AppConfig) -> None:
    """Выводит все параметры конфигурации в формате ключ-значение."""
    print(f'package={cfg.package}')
    print(f'repo={cfg.repo}')
    print(f'test_mode={cfg.test_mode}')
    print(f'version={cfg.version}')
    print(f'output={cfg.output}')
    print(f'ascii_tree={cfg.ascii_tree}')
    print(f'max_depth={cfg.max_depth}')
    print(f'reverse={cfg.reverse}')
