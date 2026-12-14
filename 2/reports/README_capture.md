# Автоматическая сборка, контрольные запуски и выпуск отчётов

## Что делает сценарий

1. `inspect_course_archive.py` проверяет архив материалов курса и извлекает список вложенных файлов и возможных дополнительных ограничений.
2. `capture_and_update_reports.py` собирает консольные проекты C++11, проект CMake и приложение Qt Widgets.
3. Программы запускаются с контрольными входными данными через псевдотерминал. Вывод считывается из реального процесса, после чего отображается в терминальном окне для сохранения снимка. Длинные таблицы разбиваются на короткие страницы с увеличенным шрифтом.
4. Блок-схемы PNG повторно строятся из исходников Graphviz DOT.
5. `create_final_reports.py` полностью пересоздаёт самостоятельные PDF, а не приклеивает новые результаты к старым версиям. В отчётах есть титульный лист, постановка и формализация задачи, схемы, актуальные листинги, контрольные тесты, снимки реального вывода и заключение.
6. `validate_submission.py` проверяет исходники, наличие комментариев, условия компиляции, снимки, структуру PDF, обязательные результаты, ZIP-архив и сохраняет превью страниц для визуального контроля.

## Запуск на Ubuntu/Debian

```bash
sudo apt-get update
sudo apt-get install -y g++ cmake make graphviz xvfb xterm xdotool imagemagick fonts-dejavu-core qtbase5-dev qt5-qmake
python3 -m pip install reportlab pymupdf pexpect pillow
python3 2/reports/inspect_course_archive.py
python3 2/reports/capture_and_update_reports.py
python3 2/reports/create_final_reports.py
python3 2/reports/validate_submission.py
```

Если графический дисплей недоступен, сценарий использует Xvfb. Снимки сохраняются в `2/reports/screenshots/actual/`, манифест — в `2/reports/captures_manifest.json`, превью контрольных страниц — в `2/reports/validation-previews/`.

## GitHub Actions

Workflow `.github/workflows/capture-reports.yml` выполняет ту же цепочку на `main` и `final-submission`. Запуски для одной ветки сериализованы, чтобы исключить конкурирующие публикации. Успешный workflow добавляет итоговые PDF, схемы, снимки и `2/Пакет_для_сдачи_вариант15.zip` в Git.

Перед отправкой проверьте данные на титульных листах и убедитесь, что все восемь PDF открываются.
