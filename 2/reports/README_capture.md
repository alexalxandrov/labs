# Автоматическая сборка, запуск программ и снимки окон

## Что делает сценарий

1. Проверяет архив материалов курса.
2. Собирает консольные проекты C++11, CMake-проект и приложение Qt Widgets.
3. Поднимает графический рабочий стол Linux в отдельной сессии Xvfb: оконный менеджер Openbox, панель tint2 и настоящие окна xterm.
4. Запускает каждый собранный исполняемый файл непосредственно внутри своего окна терминала.
5. Вводит контрольные данные через клавиатуру, дожидается результата и снимает весь рабочий стол, а также крупный снимок самого окна программы.
6. Для длинных таблиц прокручивает реальный терминал и делает несколько кадров.
7. Пересоздаёт блок-схемы и восемь PDF-отчётов, создаёт восемь редактируемых DOCX-копий и обновляет ZIP-пакеты. Затем проверяет изображения и отчёты.

Снимки не формируются из текста и не рисуются графическим редактором. Изображения получаются средствами захвата экрана из живого графического сеанса, в котором работают собранные программы.

## Запуск на Ubuntu/Debian

```bash
sudo apt-get update
sudo apt-get install -y g++ cmake make graphviz xvfb xterm xdotool imagemagick fonts-dejavu-core qtbase5-dev qt5-qmake openbox tint2 x11-xserver-utils util-linux
python3 -m pip install reportlab pymupdf pexpect pillow python-docx
python3 2/reports/inspect_course_archive.py
python3 2/reports/capture_and_update_reports.py
python3 2/reports/create_final_reports.py
python3 2/reports/create_docx_reports.py
python3 2/reports/validate_submission.py
```

Для каждого запуска создаются две картинки:
- полный рабочий стол с открытым окном программы;
- крупный снимок самого окна терминала с результатом.

Оба изображения вставляются в соответствующий PDF и включаются в архив. Скриншоты находятся в `2/reports/screenshots/actual/`, список — в `2/reports/captures_manifest.json`.

GitHub Actions выполняет такую же последовательность на ветках проекта.
