# Визуализатор графа зависимостей (ПР №2, Вариант 18)

CLI-инструмент для анализа и визуализации зависимостей пакетов **Java (Maven)**
и тестовых графов без использования сторонних менеджеров пакетов.

## Параметры командной строки

- `--package` — имя пакета (`groupId:artifactId` для Maven или `A` в тесте).
- `--repo` — URL репозитория Maven или путь к файлу тестового графа.
- `--test-mode` — включение режима тестирования с локальным файлом.
- `--version` — версия анализируемого пакета.
- `--output` — имя файла изображения (по умолчанию `graph.png`).
- `--ascii-tree` — вывод зависимостей в виде ASCII-дерева.
- `--max-depth` — максимальная глубина анализа (по умолчанию 3).
- `--reverse` — вывод обратных зависимостей.

## Запуск и тестирование

    run.bat --package A --repo samples/simple.txt --test-mode --version 1.0 --ascii-tree --max-depth 3
    run.bat --package E --repo samples/simple.txt --test-mode --version 1.0 --reverse --ascii-tree
    python -m unittest discover -s tests
