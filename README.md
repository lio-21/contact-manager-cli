Contact Manager CLI
Консольная утилита на Python для обработки и анализа базы контактов из JSON-файла.

**Предметная область:** № 6 «Система управления контактами»
**Тип данных:** 'list[dict]'
**Формат входного файла:** '.json'
**Автор:** Клещевич Лев Викторович
**Группа:** ИТ-4
**Репозиторий:** https://github.com/lio-21/contact-manager-cli

Описание проекта
Утилита читает JSON-файл со списком контактов, нормализует данные (email, группу, рейтинг), фильтрует по группе и минимальному рейтингу, сортирует по выбранному полю, а затем сохраняет обработанные контакты или строит статистику (количество активных, средний рейтинг, распределение по группам, топ компаний). Логи пишутся в консоль и в файл 'data/app.log.'

Структура каталогов
```text
contact-manager-cli/
├── README.md
├── REPORT.md
├── LICENSE
├── requirements.txt
├── .gitignore
├── main.py
├── data/
│   └── input.json
├── examples/
│   └── profile_demo.py
├── src/
│   └── contact_manager/
│       ├── init.py
│       ├── logger.py
│       ├── analyzers/
│       │   ├── init.py
│       │   └── analyzer.py
│       ├── decorators/
│       │   ├── init.py
│       │   └── tools.py
│       ├── factories/
│       │   ├── init.py
│       │   └── transformers.py
│       └── pipeline/
│           ├── init.py
│           └── processor.py
└── tests/
    ├── init.py
    ├── test_analyzers.py
    ├── test_factories.py
    └── test_pipeline.py
