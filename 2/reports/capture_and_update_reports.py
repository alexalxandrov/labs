from __future__ import annotations

import hashlib
import json
import math
import shlex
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
DESKTOP_PROCESSES = []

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
            wrapper, "-a", "-s", "-screen 0 1600x900x24 -ac -nolisten tcp",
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


def start_desktop():
    run(["xsetroot", "-solid", "#283747"])
    environment = os.environ.copy()
    environment["LANG"] = "C.UTF-8"
    environment["LC_ALL"] = "C.UTF-8"

    window_manager = subprocess.Popen(
        ["openbox", "--sm-disable"],
        env=environment,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.PIPE,
    )
    DESKTOP_PROCESSES.append(window_manager)
    time.sleep(1.0)
    if window_manager.poll() is not None:
        message = window_manager.stderr.read().decode("utf-8", errors="replace")
        raise RuntimeError("Не удалось запустить оконный менеджер Openbox: " + message)

    panel = subprocess.Popen(
        ["tint2"],
        env=environment,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.PIPE,
    )
    DESKTOP_PROCESSES.append(panel)
    time.sleep(1.0)
    if panel.poll() is not None:
        message = panel.stderr.read().decode("utf-8", errors="replace")
        raise RuntimeError("Не удалось запустить панель рабочего стола tint2: " + message)


def close_desktop():
    for process in reversed(DESKTOP_PROCESSES):
        if process.poll() is None:
            process.terminate()
            try:
                process.wait(timeout=3)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait(timeout=3)
    DESKTOP_PROCESSES.clear()


def start_program_window(title, command, log_path):
    if log_path.exists():
        log_path.unlink()

    environment = os.environ.copy()
    environment["LANG"] = "C.UTF-8"
    environment["LC_ALL"] = "C.UTF-8"

    terminal_command = [
        "xterm", "-T", title, "-geometry", "112x30+90+55",
        "-sb", "-sl", "2000", "-fa", "DejaVu Sans Mono", "-fs", "13",
        "-bg", "#17212b", "-fg", "#e7edf3",
        "-e", "script", "-q", "-f", "-e", "-c", command, str(log_path),
    ]
    process = subprocess.Popen(
        terminal_command,
        env=environment,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.PIPE,
    )
    window_id = wait_window(title, process)
    run(["xdotool", "windowactivate", "--sync", window_id])
    run(["xdotool", "windowraise", window_id])
    time.sleep(0.35)
    return process, window_id


def wait_for_log_text(log_path, text, start_at=0, timeout=30):
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if log_path.exists():
            current = log_path.read_text(encoding="utf-8", errors="replace")
            position = current.find(text, start_at)
            if position >= 0:
                return position + len(text)
        time.sleep(0.1)

    tail = ""
    if log_path.exists():
        tail = log_path.read_text(encoding="utf-8", errors="replace")[-900:]
    raise RuntimeError(
        f"В окне программы не появился текст «{text}». Последний вывод: {tail}"
    )


def type_into_window(window_id, value):
    run(["xdotool", "windowactivate", "--sync", window_id])
    subprocess.run(
        ["xdotool", "type", "--clearmodifiers", "--delay", "20", "--file", "-"],
        input=value,
        check=True,
        text=True,
    )
    run(["xdotool", "key", "Return"])


def capture_desktop_pages(window_id, log_path, output_stem, terminal_rows=30):
    from PIL import Image

    log_text = log_path.read_text(encoding="utf-8", errors="replace")
    line_count = max(1, len(log_text.splitlines()))
    page_count = min(18, max(1, math.ceil(line_count / (terminal_rows - 3)) + 1))

    bottom_first = []
    seen = set()
    for page in range(page_count):
        run(["xdotool", "windowactivate", "--sync", window_id])
        run(["xdotool", "windowraise", window_id])
        time.sleep(0.25)

        desktop_temp = BUILD_DIR / f"{output_stem}_desktop_{page + 1}.png"
        window_temp = BUILD_DIR / f"{output_stem}_window_{page + 1}.png"
        run(["import", "-window", "root", str(desktop_temp)], stdout=subprocess.DEVNULL)
        run(["import", "-window", window_id, str(window_temp)], stdout=subprocess.DEVNULL)

        if not desktop_temp.exists() or desktop_temp.stat().st_size < 20000:
            raise RuntimeError(f"Не создан снимок рабочего стола: {desktop_temp}")
        if not window_temp.exists() or window_temp.stat().st_size < 10000:
            raise RuntimeError(f"Не создан снимок окна программы: {window_temp}")

        with Image.open(desktop_temp) as picture:
            if picture.width < 1280 or picture.height < 720:
                raise RuntimeError(
                    f"Снимок не содержит полноценный рабочий стол: {picture.size}"
                )
        with Image.open(window_temp) as picture:
            if picture.width < 700 or picture.height < 300:
                raise RuntimeError(
                    f"Снимок окна слишком мал для чтения: {picture.size}"
                )

        digest = hashlib.sha256(window_temp.read_bytes()).hexdigest()
        if digest in seen:
            desktop_temp.unlink()
            window_temp.unlink()
            break
        seen.add(digest)
        bottom_first.append((desktop_temp, window_temp))

        if page + 1 < page_count:
            run(["xdotool", "key", "--clearmodifiers", "shift+Prior"])
            time.sleep(0.25)

    images = []
    for page, (desktop_temp, window_temp) in enumerate(reversed(bottom_first), start=1):
        desktop_path = CAPTURE_DIR / f"{output_stem}_desktop_page_{page}.png"
        window_path = CAPTURE_DIR / f"{output_stem}_window_page_{page}.png"
        desktop_temp.replace(desktop_path)
        window_temp.replace(window_path)
        images.append({"desktop": desktop_path, "window": window_path})

    if not images:
        raise RuntimeError(f"Не удалось снять окно программы: {output_stem}")
    return images


def execute_terminal(binary, relative_dir, scenario):
    label = relative_dir.replace("2/", "").replace("/", " — ")
    label += " — " + scenario["name"]
    stem = safe_name(relative_dir.replace("/", "_") + "_" + scenario["name"])
    log_path = BUILD_DIR / f"{stem}.log"

    process, window_id = start_program_window(
        label, shlex.quote(str(binary)), log_path
    )
    try:
        offset = 0
        for value in scenario["inputs"]:
            offset = wait_for_log_text(log_path, ":", offset, timeout=30)
            type_into_window(window_id, value)

        wait_for_log_text(
            log_path,
            "нажмите любую клавишу для завершения программы",
            offset,
            timeout=45,
        )

        images = capture_desktop_pages(window_id, log_path, stem)

        type_into_window(window_id, "q")
        process.wait(timeout=15)
        if process.returncode != 0:
            raise RuntimeError(
                f"Программа {relative_dir} завершилась с кодом {process.returncode}"
            )
        return images
    except Exception:
        if process.poll() is None:
            process.terminate()
            try:
                process.wait(timeout=3)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait(timeout=3)
        raise


def build_all(root):
    command = ["bash", "build_all.sh"]
    result = run(
        command,
        cwd=root / "2",
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
    )
    return result.stdout


def capture_build_log(build_log):
    source_log = BUILD_DIR / "build.log"
    display_log = BUILD_DIR / "build_window.log"
    source_log.write_text(build_log, encoding="utf-8")

    command = "cat " + shlex.quote(str(source_log)) + "; sleep 20"
    process, window_id = start_program_window(
        "Сборка CMake и проектов C++", command, display_log
    )
    try:
        wait_for_log_text(
            display_log,
            "All available variant 15 projects built successfully.",
            timeout=60,
        )
        return capture_desktop_pages(
            window_id, display_log, "2_Lab1_CMake_build"
        )
    finally:
        if process.poll() is None:
            process.terminate()
            try:
                process.wait(timeout=3)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait(timeout=3)


def capture_qt(root):
    from PIL import Image

    binary = root / "2" / "build" / "qtcreator" / "HelloQtCreator"
    if not binary.exists():
        raise RuntimeError(f"Qt Creator target was not built: {binary}")

    environment = os.environ.copy()
    environment["LANG"] = "C.UTF-8"
    environment["LC_ALL"] = "C.UTF-8"
    process = subprocess.Popen(
        [str(binary)],
        env=environment,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.PIPE,
    )
    try:
        window_id = wait_window("LAB1_HELLO_QT", process)
        run(["xdotool", "windowactivate", "--sync", window_id])
        run(["xdotool", "windowraise", window_id])
        time.sleep(1.0)

        desktop_path = CAPTURE_DIR / "2_Lab1_Qt_GUI_desktop.png"
        window_path = CAPTURE_DIR / "2_Lab1_Qt_GUI_window.png"
        run(["import", "-window", "root", str(desktop_path)], stdout=subprocess.DEVNULL)
        run(["import", "-window", window_id, str(window_path)], stdout=subprocess.DEVNULL)

        with Image.open(desktop_path) as picture:
            if picture.width < 1280 or picture.height < 720:
                raise RuntimeError("Снимок Qt не содержит полноценный рабочий стол.")
        with Image.open(window_path) as picture:
            if picture.width < 200 or picture.height < 150:
                raise RuntimeError("Снимок окна Qt слишком мал.")

        return {"desktop": desktop_path, "window": window_path}
    finally:
        if process.poll() is None:
            process.terminate()
            try:
                process.wait(timeout=4)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait(timeout=3)


def render_diagrams(root):
    run(["bash", str(REPORTS / "render_diagrams.sh")], cwd=root)


def main():
    ensure_x_session()
    required_commands = (
        "g++", "cmake", "make", "qmake", "xterm", "xdotool",
        "import", "dot", "openbox", "tint2", "xsetroot", "script",
    )
    for command in required_commands:
        if not shutil.which(command):
            raise RuntimeError("Не найдена обязательная программа: " + command)

    CAPTURE_DIR.mkdir(parents=True, exist_ok=True)
    BUILD_DIR.mkdir(parents=True, exist_ok=True)
    for old in CAPTURE_DIR.glob("*.png"):
        old.unlink()

    start_desktop()
    render_diagrams(ROOT)

    build_log = build_all(ROOT)
    build_images = capture_build_log(build_log)
    qt_images = capture_qt(ROOT)
    manifest = []

    for index, image_pair in enumerate(build_images):
        manifest.append(
            {
                "lab": 1,
                "program": "CMake build",
                "scenario": "Сборка проектов CMake и C++",
                "inputs": [],
                "label": "Сборка CMake и проектов C++",
                "capture_mode": "full-desktop-and-real-window",
                "image": image_pair["window"].relative_to(ROOT).as_posix(),
                "desktop_image": image_pair["desktop"].relative_to(ROOT).as_posix(),
            }
        )

    manifest.append(
        {
            "lab": 1,
            "program": "Qt Creator",
            "scenario": "Графическое приложение Hello Qt",
            "inputs": [],
            "label": "Окно приложения Qt Widgets",
            "capture_mode": "full-desktop-and-real-window",
            "image": qt_images["window"].relative_to(ROOT).as_posix(),
            "desktop_image": qt_images["desktop"].relative_to(ROOT).as_posix(),
        }
    )

    for relative_dir, scenarios in SCENARIOS.items():
        binary = ROOT / BINARIES[relative_dir]
        if not binary.exists():
            raise RuntimeError(f"Не найдена собранная программа: {binary}")
        lab_number = int(re.search(r"Lab(\d+)", relative_dir).group(1))

        for scenario in scenarios:
            images = execute_terminal(binary, relative_dir, scenario)
            for index, image_pair in enumerate(images):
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
                        "capture_mode": "full-desktop-and-real-window",
                        "image": image_pair["window"].relative_to(ROOT).as_posix(),
                        "desktop_image": image_pair["desktop"].relative_to(ROOT).as_posix(),
                    }
                )

    MANIFEST.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    screenshot_count = len(list(CAPTURE_DIR.glob("*.png")))
    expected_minimum = 2 * (sum(len(items) for items in SCENARIOS.values()) + 2)
    if screenshot_count < expected_minimum:
        raise RuntimeError(
            f"Создано только {screenshot_count} снимков; ожидалось не менее {expected_minimum}."
        )

    print("Все программы собраны и запущены в настоящих окнах терминала.")
    print(f"Создано снимков рабочего стола и окон: {screenshot_count}")
    print(f"Манифест: {MANIFEST.relative_to(ROOT)}")

if __name__ == "__main__":
    import atexit
    atexit.register(close_desktop)
    main()
