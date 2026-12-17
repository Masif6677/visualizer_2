"""Получение прямых зависимостей пакетов Maven без сторонних утилит."""

from typing import List
from urllib.error import URLError
from urllib.request import urlopen
import xml.etree.ElementTree as ET

TIMEOUT_SECONDS = 10
COORD_PARTS_COUNT = 2
GROUP_INDEX = 0
ARTIFACT_INDEX = 1


def build_pom_url(repo_url: str, package: str, version: str) -> str:
    """Формирует URL к POM-файлу Maven по координатам group:artifact."""
    parts = package.split(':')
    if len(parts) != COORD_PARTS_COUNT:
        raise ValueError('Имя пакета Maven должно быть вида group:artifact')
    group_path = parts[GROUP_INDEX].replace('.', '/')
    artifact = parts[ARTIFACT_INDEX]
    base = repo_url.rstrip('/')
    return f'{base}/{group_path}/{artifact}/{version}/{artifact}-{version}.pom'


def fetch_pom_xml(url: str) -> str:
    """Скачивает текст POM-файла по HTTP/HTTPS."""
    try:
        with urlopen(url, timeout=TIMEOUT_SECONDS) as resp:
            return resp.read().decode('utf-8', errors='replace')
    except URLError as err:
        raise RuntimeError(f'Не удалось загрузить POM {url}: {err}') from err


def _strip_ns(tag: str) -> str:
    """Удаляет XML-пространство имен из имени тега."""
    if '}' in tag:
        return tag.split('}', 1)[1]
    return tag


def parse_direct_dependencies(xml_text: str) -> List[str]:
    """Извлекает прямые зависимости из текста Maven POM XML."""
    root = ET.fromstring(xml_text)
    deps: List[str] = []
    for elem in root:
        if _strip_ns(elem.tag) != 'dependencies':
            continue
        for dep in elem:
            if _strip_ns(dep.tag) != 'dependency':
                continue
            parsed = _extract_dep_name(dep)
            if parsed:
                deps.append(parsed)
    return deps


def _extract_dep_name(dep: ET.Element) -> str:
    """Собирает строку groupId:artifactId:version из тега dependency."""
    group = ''
    artifact = ''
    version = ''
    for child in dep:
        name = _strip_ns(child.tag)
        text = (child.text or '').strip()
        if name == 'groupId':
            group = text
        elif name == 'artifactId':
            artifact = text
        elif name == 'version':
            version = text
    if not group or not artifact:
        return ''
    return f'{group}:{artifact}:{version}' if version else f'{group}:{artifact}'


def get_direct_deps(repo_url: str, package: str, version: str) -> List[str]:
    """Возвращает список прямых зависимостей Maven-пакета."""
    url = build_pom_url(repo_url, package, version)
    xml_text = fetch_pom_xml(url)
    return parse_direct_dependencies(xml_text)
