from __future__ import annotations

import atexit
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LAB_ROOT = ROOT / "2"
REPORTS = LAB_ROOT / "reports"
CAPTURE_DIR = REPORTS / "screenshots" / "actual"
BUILD_DIR = REPORTS / ".build"
MANIFEST = REPORTS / "captures_manifest.json"
CAPTURE_TERMINAL = None

SCENARIOS = {
    "2/Lab1": [
        {"name": "Консольное приложение", "inputs": []},
    ],
    "2/Lab3": [
        {"name": "Тест 1", "inputs": ["-1.462 0.577"]},
        {"name": "Тест 2", "inputs": ["1 0.5"]},
        {"name": "Тест 3", "inputs": ["-0.5 1.2"]},
    ],
    **{
        f"2/Lab4/pr{i}": [
            {"name": "Тест 1", "inputs": ["-1.462 0.577"]},
            {"name": "Тест 2", "inputs": ["1 0.5"]},
            {"name": "Тест 3", "inputs": ["-0.5 1.2"]},
        ]
        for i in range(1, 6)
    },
    "2/Lab5": [
        {"name": "Три окружности", "inputs": ["6.283185307 12.566370614 18.849555922"]},
    ],
    "2/Lab6/Part1_Glasses": [
        {"name": "Точка в левом квадрате", "inputs": ["-1.5 0"]},
        {"name": "Точка в правом квадрате", "inputs": ["1.5 0"]},
        {"name": "Точка на дуге", "inputs": ["0 1"]},
        {"name": "Точка вне области", "inputs": ["0 0"]},
    ],
    "2/Lab6/Part2_Function": [
        {"name": "Ветвь x меньше 2 — метод 1", "inputs": ["1 2 3", "1"]},
        {"name": "Ветвь x меньше 2 — метод 2", "inputs": ["1 2 3", "2"]},
        {"name": "Граница x равно 2 — метод 1", "inputs": ["2 2 3", "1"]},
        {"name": "Граница x равно 2 — метод 2", "inputs": ["2 2 3", "2"]},
        {"name": "Средняя ветвь — метод 1", "inputs": ["2.5 2 3", "1"]},
        {"name": "Средняя ветвь — метод 2", "inputs": ["2.5 2 3", "2"]},
        {"name": "Граница x равно 3 — метод 1", "inputs": ["3 2 3", "1"]},
        {"name": "Граница x равно 3 — метод 2", "inputs": ["3 2 3", "2"]},
        {"name": "Ветвь x больше 3 — метод 1", "inputs": ["4.5 2 3", "1"]},
        {"name": "Ветвь x больше 3 — метод 2", "inputs": ["4.5 2 3", "2"]},
    ],
    "2/Lab7/Part1": [
        {"name": "Табуляция варианта 15", "inputs": ["0.1", "1.5", "0.1"]},
    ],
    "2/Lab7/Part2": [
        {"name": "Двумерная сетка варианта 15", "inputs": ["-2", "5", "0.7", "0", "3", "0.3"]},
    ],
    "2/Lab8": [
        {"name": "Граница n равно 2", "inputs": ["2"]},
        {"name": "Контроль n равно 200", "inputs": ["200"]},
        {"name": "Граница n равно 501", "inputs": ["501"]},
        {"name": "Граница n равно 626", "inputs": ["626"]},
        {"name": "Повторный ввод при n равно 1", "inputs": ["1", "2"]},
    ],
    "2/Lab9": [
        {"name": "Минимальный массив N равно 1", "inputs": ["1", "-5 5"]},
        {"name": "Средний массив без седловой точки", "inputs": ["15", "-10 10"]},
        {"name": "Максимальный массив N равно 100", "inputs": ["100", "-100 100"]},
        {"name": "Одинаковые элементы a равно b", "inputs": ["10", "7 7"]},
        {"name": "Автоматическая перестановка границ", "inputs": ["10", "10 -10"]},
        {"name": "Повторный ввод при N равно 0", "inputs": ["0", "1", "0 0"]},
    ],
}

BINARIES = {
    "2/Lab1": "2/build/lab1-cmake/HelloConsole",
    "2/Lab3": "2/build/lab3",
    **{f"2/Lab4/pr{i}": f"2/build/lab4-pr{i}" for i in range(1, 6)},
    "2/Lab5": "2/build/lab5",
    "2/Lab6/Part1_Glasses": "2/build/lab6-glasses",
    "2/Lab6/Part2_Function": "2/build/lab6-function",
    "2/Lab7/Part1": "2/build/lab7-part1",
    "2/Lab7/Part2": "2/build/lab7-part2",
    "2/Lab8": "2/build/lab8",
    "2/Lab9": "2/build/lab9",
}


def run(command, **kwargs):
    return subprocess.run(command, check=True, text=True, **kwargs)


def ensure_x_session():
    if os.environ.get("DISPLAY"):
        return
    wrapper = shutil.which("xvfb-run")
    if not wrapper:
        raise RuntimeError("Не найдены DISPLAY и xvfb-run.")
    os.execvp(
        wrapper,
        [
            wrapper, "-a", "-s", "-screen 0 1920x1080x24 -ac -nolisten tcp",
            sys.executable, str(Path(__file__).resolve()), "--inside-xvfb",
        ],
    )


def safe_name(value):
    return re.sub(r"[^A-Za-zА-Яа-я0-9_-]+", "_", value.strip()).strip("_") or "test"


def wait_window(title, process, timeout=120):
    attempts = int(timeout / 0.1)
    for attempt in range(attempts):
        found = subprocess.run(
            ["xdotool", "search", "--onlyvisible", "--name", title],
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
        )
        if found.returncode == 0 and found.stdout.strip():
            return found.stdout.strip().splitlines()[-1]
        if process.poll() is not None and attempt >= 30:
            error = process.stderr.read().decode("utf-8", errors="replace") if process.stderr else ""
            raise RuntimeError(
                f"Окно {title} не появилось; код {process.returncode}. {error.strip()}"
            )
        time.sleep(0.1)
    raise RuntimeError(f"Не найдено окно {title}; код процесса: {process.poll()}.")


def shot(window_id, path):
    run(["import", "-window", window_id, str(path)], stdout=subprocess.DEVNULL)
    if not path.exists() or path.stat().st_size < 5000:
        raise RuntimeError(f"Не создан снимок окна: {path}")


def start_capture_terminal():
    global CAPTURE_TERMINAL
    if CAPTURE_TERMINAL is not None:
        return CAPTURE_TERMINAL

    fifo = BUILD_DIR / "capture_terminal.fifo"
    if fifo.exists():
        fifo.unlink()
    os.mkfifo(fifo)

    title = "CAPTURE_TERMINAL"
    command = [
        "xterm", "-T", title, "-geometry", "80x12", "-sl", "300",
        "-fa", "DejaVu Sans Mono", "-fs", "16", "-hold", "-e",
        "cat", str(fifo),
    ]
    process = subprocess.Popen(
        command, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE
    )
    try:
        window_id = wait_window(title, process)
        writer = open(fifo, "w", encoding="utf-8", buffering=1)
    except Exception:
        process.terminate()
        process.wait(timeout=3)
        if fifo.exists():
            fifo.unlink()
        raise

    CAPTURE_TERMINAL = {
        "process": process,
        "window_id": window_id,
        "writer": writer,
        "fifo": fifo,
    }
    return CAPTURE_TERMINAL


def close_capture_terminal():
    global CAPTURE_TERMINAL
    if CAPTURE_TERMINAL is None:
        return

    process = CAPTURE_TERMINAL["process"]
    writer = CAPTURE_TERMINAL["writer"]
    fifo = CAPTURE_TERMINAL["fifo"]

    try:
        writer.close()
    except Exception:
        pass

    if process.poll() is None:
        process.terminate()
        try:
            process.wait(timeout=3)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait(timeout=3)

    if fifo.exists():
        fifo.unlink()
    CAPTURE_TERMINAL = None


def capture_text_window(title, text, output_stem):
    lines = text.splitlines() or ["(пустой вывод)"]
    page_size = 9
    images = []
    terminal = start_capture_terminal()

    for page, offset in enumerate(range(0, len(lines), page_size), start=1):
        shown_lines = [title] + lines[offset:offset + page_size]
        screen_text = "\x1b[2J\x1b[H\x1b[?25l" + "\n".join(shown_lines) + "\n"
        terminal["writer"].write(screen_text)
        terminal["writer"].flush()
        time.sleep(0.35)

        image_path = CAPTURE_DIR / f"{output_stem}_page_{page}.png"
        shot(terminal["window_id"], image_path)
        images.append(image_path)

    return images


def execute_terminal(binary, relative_dir, scenario):
    import io
    import pexpect

    child = pexpect.spawn(
        str(binary),
        encoding="utf-8",
        codec_errors="replace",
        timeout=120,
        dimensions=(42, 145),
    )
    captured = io.StringIO()
    child.logfile_read = captured

    for value in scenario["inputs"]:
        child.expect_exact(":")
        child.sendline(value)

    child.expect_exact("нажмите любую клавишу для завершения программы")
    child.setecho(False)
    child.sendline("q")
    child.expect(pexpect.EOF, timeout=15)
    child.close()

    output = captured.getvalue()
    if not output.strip():
        raise RuntimeError(f"Программа не выдала консольный вывод: {relative_dir}")

    label = relative_dir.replace("2/", "").replace("/", " — ")
    label += " — " + scenario["name"]
    stem = safe_name(relative_dir.replace("/", "_") + "_" + scenario["name"])
    images = capture_text_window(label, output, stem)
    return images


def build_all(root):
    command = ["bash", "build_all.sh"]
    result = run(
        command,
        cwd=root / "2",
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
    )
    return result.stdout


def capture_qt(root):
    binary = root / "2" / "build" / "qtcreator" / "HelloQtCreator"
    if not binary.exists():
        raise RuntimeError(f"Qt Creator target was not built: {binary}")
    env = os.environ.copy()
    env["LANG"] = "C.UTF-8"
    env["LC_ALL"] = "C.UTF-8"
    process = subprocess.Popen(
        [str(binary)], env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
    )
    window_id = wait_window("LAB1_HELLO_QT", process)
    time.sleep(1.0)
    image_path = CAPTURE_DIR / "2_Lab1_Qt_GUI.png"
    shot(window_id, image_path)
    process.terminate()
    try:
        process.wait(timeout=4)
    except subprocess.TimeoutExpired:
        process.kill()
        process.wait(timeout=3)
    return image_path


def render_diagrams(root):
    run(["bash", str(REPORTS / "render_diagrams.sh")], cwd=root)


def main():
    ensure_x_session()
    for command in ("g++", "cmake", "make", "qmake", "xterm", "xdotool", "import", "dot"):
        if not shutil.which(command):
            raise RuntimeError("Не найдена обязательная программа: " + command)

    CAPTURE_DIR.mkdir(parents=True, exist_ok=True)
    BUILD_DIR.mkdir(parents=True, exist_ok=True)
    for old in CAPTURE_DIR.glob("*.png"):
        old.unlink()

    render_diagrams(ROOT)

    build_log = build_all(ROOT)
    build_images = capture_text_window(
        "CMake и сборка всех проектов", build_log, "2_Lab1_CMake_build"
    )
    qt_image = capture_qt(ROOT)

    manifest = []
    for relative_dir, scenarios in SCENARIOS.items():
        binary = ROOT / BINARIES[relative_dir]
        if not binary.exists():
            raise RuntimeError(f"Не найдена собранная программа: {binary}")
        lab_number = int(re.search(r"Lab(\d+)", relative_dir).group(1))
        for scenario in scenarios:
            images = execute_terminal(binary, relative_dir, scenario)
            for index, image_path in enumerate(images):
                label = relative_dir.replace("2/", "").replace("/", " — ")
                label += " — " + scenario["name"]
                if index:
                    label += f" — продолжение {index + 1}"
                manifest.append(
                    {
                        "lab": lab_number,
                        "program": relative_dir,
                        "scenario": scenario["name"],
                        "inputs": scenario["inputs"],
                        "label": label,
                        "image": image_path.relative_to(ROOT).as_posix(),
                    }
                )

    manifest.append(
        {
            "lab": 1,
            "program": "CMake build",
            "scenario": "Сборка проекта CMake и консольных проектов",
            "inputs": [],
            "label": "Реальный вывод сборки CMake и g++",
            "image": build_images[0].relative_to(ROOT).as_posix(),
        }
    )
    manifest.append(
        {
            "lab": 1,
            "program": "Qt Creator",
            "scenario": "Графическое приложение Hello Qt",
            "inputs": [],
            "label": "Работающее приложение Qt Widgets",
            "image": qt_image.relative_to(ROOT).as_posix(),
        }
    )

    MANIFEST.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    screenshot_count = len(list(CAPTURE_DIR.glob("*.png")))
    expected_minimum = sum(len(items) for items in SCENARIOS.values()) + 2
    if screenshot_count < expected_minimum:
        raise RuntimeError(
            f"Создано только {screenshot_count} снимков; ожидалось не менее {expected_minimum}."
        )

    print(f"Собраны все консольные проекты и Qt Widgets.")
    print(f"Создано снимков фактического вывода: {screenshot_count}")
    print(f"Манифест: {MANIFEST.relative_to(ROOT)}")


if __name__ == "__main__":
    atexit.register(close_capture_terminal)
    main()
