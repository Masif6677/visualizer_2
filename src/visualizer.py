"""Генерация Mermaid, ASCII-дерева и сохранение PNG."""

import base64
from pathlib import Path
from typing import Dict, List, Set
from urllib.error import URLError
from urllib.request import urlopen

TIMEOUT_SECONDS = 15
LAST_INDEX_OFFSET = 1


def to_mermaid(graph: Dict[str, List[str]]) -> str:
    """Формирует текстовое описание графа на языке Mermaid."""
    lines = ['graph TD']
    for src, targets in graph.items():
        if not targets:
            continue
        src_id = src.replace(':', '_').replace('.', '_').replace('-', '_')
        for dst in targets:
            dst_id = dst.replace(':', '_').replace('.', '_').replace('-', '_')
            lines.append(f'    {src_id}["{src}"] --> {dst_id}["{dst}"]')
    return '\n'.join(lines)


def save_mermaid_png(mermaid_text: str, output_path: str) -> None:
    """Сохраняет диаграмму Mermaid в PNG через сервис mermaid.ink."""
    encoded = base64.urlsafe_b64encode(
        mermaid_text.encode('utf-8')
    ).decode('ascii')
    url = f'https://mermaid.ink/img/{encoded}'
    try:
        with urlopen(url, timeout=TIMEOUT_SECONDS) as resp:
            Path(output_path).write_bytes(resp.read())
    except URLError as err:
        raise RuntimeError(f'Не удалось сохранить PNG: {err}') from err


def format_ascii_tree(
    root: str,
    graph: Dict[str, List[str]],
    prefix: str = '',
    visited: Set[str] | None = None,
) -> List[str]:
    """Формирует строки ASCII-дерева зависимостей."""
    if visited is None:
        visited = set()
    if root in visited:
        return [f'{prefix}{root} (цикл)']
    visited = visited | {root}
    lines = [f'{prefix}{root}']
    children = graph.get(root, [])
    for idx, child in enumerate(children):
        is_last = idx == len(children) - LAST_INDEX_OFFSET
        branch = '└── ' if is_last else '├── '
        sub_prefix = prefix + ('    ' if is_last else '│   ')
        child_lines = format_ascii_tree(child, graph, '', visited)
        lines.append(f'{prefix}{branch}{child_lines[0]}')
        for sub in child_lines[1:]:
            lines.append(f'{sub_prefix}{sub}')
    return lines
