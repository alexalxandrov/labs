from __future__ import annotations

import json
import re
import shutil
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape

import fitz
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    Image,
    PageBreak,
    Paragraph,
    Preformatted,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

ROOT = Path(__file__).resolve().parents[2]
LAB_ROOT = ROOT / "2"
REPORTS = LAB_ROOT / "reports"
CAPTURE_DIR = REPORTS / "screenshots" / "actual"
BUILD_DIR = REPORTS / ".build"
MANIFEST = REPORTS / "captures_manifest.json"
PACKAGE = LAB_ROOT / "Пакет_для_сдачи_вариант15.zip"

FONT_PATH = Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
FONT_BOLD_PATH = Path("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
MONO_PATH = Path("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf")

SOURCE_FILES = {
    1: [
        "2/Lab1/main.cpp",
        "2/Lab1/CMakeLists.txt",
        "2/Lab1/QtCreator/main.cpp",
        "2/Lab1/QtCreator/HelloQtCreator.pro",
    ],
    3: ["2/Lab3/main.cpp"],
    4: [
        "2/Lab4/pr1/main.cpp",
        "2/Lab4/pr2/main.cpp",
        "2/Lab4/pr3/main.cpp",
        "2/Lab4/pr4/main.cpp",
        "2/Lab4/pr5/main.cpp",
        "2/Lab4/pr5/function.cpp",
    ],
    5: ["2/Lab5/main.cpp", "2/Lab5/Calc.cpp", "2/Lab5/GetPut.cpp"],
    6: [
        "2/Lab6/Part1_Glasses/main.cpp",
        "2/Lab6/Part1_Glasses/functions.cpp",
        "2/Lab6/Part1_Glasses/input_output.cpp",
        "2/Lab6/Part2_Function/main.cpp",
        "2/Lab6/Part2_Function/functions.cpp",
        "2/Lab6/Part2_Function/input_output.cpp",
    ],
    7: [
        "2/Lab7/Part1/main.cpp",
        "2/Lab7/Part1/Calc.cpp",
        "2/Lab7/Part1/InputOutput.cpp",
        "2/Lab7/Part2/main.cpp",
        "2/Lab7/Part2/Calc.cpp",
        "2/Lab7/Part2/InputOutput.cpp",
    ],
    8: ["2/Lab8/main.cpp", "2/Lab8/Calc.cpp", "2/Lab8/InputOutput.cpp"],
    9: [
        "2/Lab9/main.cpp",
        "2/Lab9/ArrayFunctions.cpp",
        "2/Lab9/InputOutput.cpp",
    ],
}

DIAGRAMS = {
    1: [("2/reports/diagrams/исправленные/ЛР1.png", "Рисунок 1.1 — Схема алгоритма консольного приложения: вывод сведений и ожидание ввода.")],
    3: [("2/reports/diagrams/исправленные/ЛР3.png", "Рисунок 3.1 — Схема вычислений и преобразований типов.")],
    4: [
        ("2/reports/diagrams/исправленные/ЛР4.png", "Рисунок 4.1 — Проект 1: функция с возвращаемым значением определена до main()."),
        ("2/reports/diagrams/исправленные/ЛР4_main.png", "Рисунок 4.2 — Проект 2: алгоритм главной функции main()."),
        ("2/reports/diagrams/исправленные/ЛР4_функция.png", "Рисунок 4.3 — Проект 2: алгоритм функции, определённой после main()."),
        ("2/reports/diagrams/исправленные/ЛР4_функция_по_ссылке.png", "Рисунок 4.4 — Проект 3: результат вычисления передаётся через выходной параметр по ссылке."),
        ("2/reports/diagrams/исправленные/ЛР4_функция_глобальные.png", "Рисунок 4.5 — Проект 4: обмен данными через глобальные переменные."),
        ("2/reports/diagrams/исправленные/ЛР4_main.png", "Рисунок 4.6 — Проект 5: main() вызывает функцию, реализация которой расположена в отдельном исходном файле."),
    ],
    5: [
        ("2/reports/diagrams/исправленные/ЛР5.png", "Рисунок 5.1 — Детализированная схема вычисления площадей."),
        ("2/reports/diagrams/исправленные/ЛР5_иерархия.png", "Рисунок 5.2 — Иерархия пользовательских процедур."),
    ],
    6: [
        ("2/reports/diagrams/исправленные/ЛР6_геометрия_способ1.png", "Рисунок 6.1 — Геометрическая задача: сложное логическое условие."),
        ("2/reports/diagrams/исправленные/ЛР6_геометрия_способ2.png", "Рисунок 6.2 — Геометрическая задача: вложенные условия."),
        ("2/reports/diagrams/исправленные/ЛР6_геометрия_способ3.png", "Рисунок 6.3 — Геометрическая задача: составное логическое выражение."),
        ("2/reports/diagrams/исправленные/ЛР6_часть2.png", "Рисунок 6.4 — Схема кусочной функции варианта 15."),
    ],
    7: [
        ("2/reports/diagrams/исправленные/ЛР7_часть1.png", "Рисунок 7.1 — Схема регулярного цикла табуляции."),
        ("2/reports/diagrams/исправленные/ЛР7_часть2.png", "Рисунок 7.2 — Схема двух вложенных циклов и условия z > 0.1."),
        ("2/reports/diagrams/исправленные/ЛР7_функция.png", "Рисунок 7.3 — Схема вычисления кусочной функции z(x,y)."),
    ],
    8: [("2/reports/diagrams/исправленные/ЛР8.png", "Рисунок 8.1 — Схема итеративного поиска степени пятёрки.")],
    9: [
        ("2/reports/diagrams/исправленные/ЛР9_итоговая.png", "Рисунок 9.1 — Общая схема формирования массива и анализа седловых точек."),
        ("2/reports/diagrams/исправленные/ЛР9_префиксные_максимумы.png", "Рисунок 9.2 — Построение массива префиксных максимумов."),
        ("2/reports/diagrams/исправленные/ЛР9_суффиксные_минимумы.png", "Рисунок 9.3 — Построение массива суффиксных минимумов."),
        ("2/reports/diagrams/исправленные/ЛР9_поиск_седловых.png", "Рисунок 9.4 — Проверка условия седловой точки."),
        ("2/reports/diagrams/исправленные/ЛР9_ближайший_элемент.png", "Рисунок 9.5 — Поиск элемента с минимальной суммой отклонений."),
    ],
}

CONTENT = {
    1: {
        "title": "Инструментальные компоненты экосистемы C++: конфигурирование среды разработки и сборки кроссплатформенных приложений",
        "objective": "Изучить структуру проекта C++, настройку сборки CMake, запуск консольного приложения и создание простого графического приложения Qt Widgets.",
        "general": "Создать проекты, которые собираются компилятором C++: консольное приложение выводит приветствие, сведения о компиляторе, стандарте языка и данные студента; приложение Qt Widgets выводит те же идентификационные сведения в графическом окне.",
        "task": "Вариант 15. Консольная программа HelloConsole и графическая программа Hello Qt. Проект консольной программы конфигурируется CMake и собирается отдельно от Qt-проекта.",
        "formal": "Вычислительной формулы нет. Результат — корректный вывод сведений и успешное завершение сборки. Для Windows включается windows.h и настраивается кодовая страница консоли; для Linux используется UTF-8 и ожидание ввода символа перед завершением.",
        "algorithm": "Для консольного проекта: начать выполнение, вывести приветствие, определить макрос компилятора и вывести его версию, вывести значение __cplusplus, вывести Ф.И.О., группу и вариант, дождаться ввода символа и завершить работу. Для Qt-проекта: создать QApplication и QLabel, установить текст и выравнивание, показать окно и запустить цикл обработки событий.",
        "proof": "Сборка выполняется командой CMake из каталога проекта, затем запускается исполняемый файл. Отдельно собирается Qt Widgets Application. На снимках ниже приведены фактический вывод консольной программы, лог сборки и работа окна Qt.",
        "conclusion": "Подготовлены два независимых проекта: консольный C++11/CMake и графический Qt Widgets. Условная компиляция разделяет Windows-специфичный код и переносимую часть приложения.",
        "tests": [
            ["Проверка", "Ожидаемый результат"],
            ["CMake configure и build", "Конфигурация и сборка завершаются без ошибок."],
            ["Запуск HelloConsole", "Выводятся приветствие, компилятор, стандарт C++, студент, группа и вариант 15."],
            ["Запуск Hello Qt", "Открывается окно с Ф.И.О., группой, вариантом 15 и надписью Hello, Qt!."],
        ],
    },
    3: {
        "title": "Разработка простейших проектов с использованием основных средств языка программирования VC++",
        "objective": "Закрепить запись арифметических выражений на C++, преобразование вещественных значений в целые типы и различие префиксного и постфиксного инкремента.",
        "general": "Ввести исходные данные x и y, вычислить заданное выражение, получить целые значения разными способами преобразования, вывести результаты и проверить действие инкрементов.",
        "task": "Вариант 15: при x = −1.462 и y = 0.577 вычислить c = 1/(2π) − x·√(2500y)·|cos(x³)|. Дополнительно выполнить неявное и явное усечение, округление вверх и вниз, операции ++k и l++.",
        "formal": "c = 1/(2π) − x·sqrt(2500·y)·abs(cos(x·x·x)). k = c — неявное преобразование double в int; l = static_cast<int>(c) — явное усечение; m = ceil(c) — округление вверх; n = floor(c) — округление вниз. Для отрицательного c усечение идёт к нулю, а floor — к ближайшему меньшему целому.",
        "algorithm": "Ввести x,y; вычислить c; присвоить c переменным k,l,m,n; вывести c и целые значения; вывести результат ++k; вывести результат l++; повторно вывести k и l; завершить программу.",
        "proof": "Для x = −1.462 и y = 0.577 вычисление даёт c = 55.678596. Следовательно, k=l=55, m=56, n=55; после ++k переменная k равна 56; операция l++ сначала выдаёт 55, затем l становится 56. Для второго набора c = −18.943416: усечение даёт −18, ceil — −18, floor — −19. Для третьего набора c = 27.331607: усечение 27, ceil 28, floor 27.",
        "conclusion": "Реализованы вычисление выражения, два способа усечения, округление вверх и вниз, префиксный и постфиксный инкременты. Результаты согласуются с правилами преобразования double в int и функциями ceil/floor.",
        "tests": [
            ["x", "y", "c", "int/усечение", "ceil", "floor"],
            ["−1.462", "0.577", "55.678596", "55", "56", "55"],
            ["1", "0.5", "−18.943416", "−18", "−18", "−19"],
            ["−0.5", "1.2", "27.331607", "27", "28", "27"],
        ],
    },
    4: {
        "title": "Разработка консольных проектов Visual Studio с использованием функций VC++",
        "objective": "Освоить объявление, определение и вызов пользовательских функций, а также разные способы передачи входных и выходных данных.",
        "general": "Реализовать одно вычисление пятью отдельными консольными проектами, меняя способ определения функции и способ передачи результата.",
        "task": "Вариант 15. Для трёх наборов x,y вычислить c = 1/(2π) − x·√(2500y)·|cos(x³)| в пяти проектах: функция перед main, функция после main, выходной параметр по ссылке, глобальные переменные, функция в отдельном исходном файле.",
        "formal": "Используется одна математическая формула: c = 1/(2π) − x·sqrt(2500·y)·abs(cos(x³)). Проекты должны различаться организацией функции, но не вычисляемым выражением.",
        "algorithm": "Каждый проект считывает x,y, вызывает свою реализацию func и выводит c. В pr1 функция определена до main; в pr2 после main; в pr3 значение записывается в ссылочный параметр; в pr4 используются глобальные переменные; в pr5 определение func размещено в отдельном файле function.cpp.",
        "proof": "Для всех пяти вариантов результаты должны совпадать на каждом наборе исходных данных, поскольку математическая формула одинакова. Контрольные значения: 55.678596 при (−1.462;0.577), −18.943416 при (1;0.5) и 27.331607 при (−0.5;1.2).",
        "conclusion": "Собраны пять независимых проектов, демонстрирующих разные способы организации функции и передачи результата. Сравнение контрольных запусков подтверждает совпадение вычислений.",
        "tests": [
            ["x", "y", "Ожидаемый c для pr1–pr5"],
            ["−1.462", "0.577", "55.678596"],
            ["1", "0.5", "−18.943416"],
            ["−0.5", "1.2", "27.331607"],
        ],
    },
    5: {
        "title": "Разработка алгоритмов решения сложных задач методом пошаговой детализации и их программная реализация",
        "objective": "Освоить пошаговую детализацию: разложить задачу на ввод данных, вычисление результата, вспомогательные процедуры и вывод.",
        "general": "Разработать иерархию пользовательских процедур и реализовать обмен значениями через параметры, без использования глобальных переменных.",
        "task": "Вариант 15. Определить площади трёх кругов, если известны длины ограничивающих их окружностей L1,L2,L3.",
        "formal": "Для каждой окружности R = L/(2π). Площадь S = πR². Подстановка радиуса даёт S = L²/(4π). Для трёх входных длин вычисляются S1,S2,S3.",
        "algorithm": "Верхний уровень main вызывает GetLengths, затем CompAreas и PutAreas. CompAreas трижды вызывает CircleArea. CircleArea вычисляет π, радиус и площадь одного круга. Такой порядок соответствует пошаговой детализации от общей задачи к элементарному вычислению.",
        "proof": "Для длин L1=2π, L2=4π, L3=6π получаются радиусы 1, 2, 3 и площади π, 4π, 9π. Численно это 3.141593, 12.566371 и 28.274334. Значения подтверждаются формулой S=L²/(4π).",
        "conclusion": "Задача разделена на независимые процедуры ввода, вычисления и вывода. Данные передаются через параметры и ссылки; глобальные переменные не используются.",
        "tests": [
            ["Длина окружности", "Радиус", "Площадь"],
            ["2π", "1", "3.141593"],
            ["4π", "2", "12.566371"],
            ["6π", "3", "28.274334"],
        ],
    },
    6: {
        "title": "Программная реализация типовых алгоритмов с разветвляющимися структурами",
        "objective": "Изучить условные операторы, вложенные условия и составные логические выражения на геометрической и функциональной задачах.",
        "general": "Реализовать геометрическую проверку тремя способами и вычисление кусочной функции двумя способами.",
        "task": "Вариант 15, часть 1: определить принадлежность точки области «дедушкины очки», составленной из квадратов со сторонами 1 и центрами (−1.5,0), (1.5,0) и верхней полуокружности радиуса 1 с центром в начале координат. Часть 2: реализовать заданную кусочную функцию s(x).",
        "formal": "Геометрическая область является объединением двух квадратов: −2≤x≤−1 или 1≤x≤2 при −0.5≤y≤0.5, и верхней полуокружности: −1≤x≤1, y≥0, |x²+y²−1|<ε. Для части 2: s=a·sin(x)+b·cos(x), если x<2; s=max(x³,eˣ,1000), если x>3; иначе s=min(sin(x)/x, max(aˣ,x³), x·ln²(x)).",
        "algorithm": "Часть 1: проверить точку по трём фигурам; объединить результаты логическим ИЛИ. Реализовать условие сложным логическим выражением, вложенными if и отдельным составным выражением. Часть 2: сначала проверить x<2, затем x>3; в оставшемся случае вычислить минимум трёх выражений. Два метода должны давать одинаковый результат.",
        "proof": "Для геометрии контрольные точки (−1.5,0), (1.5,0), (0,1) принадлежат области; (0,0) не принадлежит. Для кусочной функции при a=2,b=3: x=1 даёт 3.303849; x=2.5 даёт 0.239389; x=4.5 даёт 1000.0. Оба метода вычисления дают одинаковые значения для каждой ветви. На границах x=2 и x=3 применяется средняя ветвь.",
        "conclusion": "Геометрическая проверка реализована тремя требуемыми способами. Кусочная функция варианта 15 реализована двумя способами с одинаковыми результатами на всех трёх ветвях.",
        "tests": [
            ["Задача", "Входные данные", "Ожидаемый результат"],
            ["Геометрия", "(−1.5; 0)", "Принадлежит"],
            ["Геометрия", "(1.5; 0)", "Принадлежит"],
            ["Геометрия", "(0; 1)", "Принадлежит"],
            ["Геометрия", "(0; 0)", "Не принадлежит"],
            ["Функция, ветвь 1", "x=1, a=2, b=3", "s=3.303849"],
            ["Функция, граница", "x=2, a=2, b=3", "s=0.454649; средняя ветвь"],
            ["Функция, ветвь 3", "x=2.5, a=2, b=3", "s=0.239389"],
            ["Функция, граница", "x=3, a=2, b=3", "s=0.047040; средняя ветвь"],
            ["Функция, ветвь 2", "x=4.5, a=2, b=3", "s=1000.000000"],
        ],
    },
    7: {
        "title": "Программная реализация типовых алгоритмов с регулярными циклическими структурами",
        "objective": "Освоить цикл с известным числом повторений и вложенные циклы при обработке двумерной сетки.",
        "general": "Сформировать таблицу значений функций на заданных отрезках и вычислить требуемые агрегаты по результатам табуляции.",
        "task": "Часть 1, вариант 15: построить таблицу y=x+1/x на [0.1;1.5] с шагом 0.1 и найти минимум. Часть 2: построить таблицу z(x,y) на x∈[−2;5] с шагом 0.7 и y∈[0;3] с шагом 0.3; вычислить сумму и количество значений, строго больших 0.1.",
        "formal": "Для части 1: y=x+1/x. Минимум на заданной сетке равен 2 при x=1. Для части 2: z=sin²(x³)+y, если −1≤x≤4 и 1≤y≤2; z=x−3+y, если −2<x<−1 и 0<y<1; в остальных случаях z=eˣ. Учитываются только значения z>0.1, без взятия модуля.",
        "algorithm": "Часть 1: вычислить количество шагов, установить начальный минимум, пройти цикл for по x и обновлять минимум. Часть 2: внешний цикл перебирает x, внутренний — y; для каждой пары вычисляется z, значение выводится в таблицу, при z>0.1 оно добавляется к сумме и увеличивает счётчик.",
        "proof": "В части 1 на сетке минимальное значение равно 2 при x=1. В части 2 формируется сетка 11×11, то есть 121 пара (x,y). При проверке именно z>0.1 сумма равна 3061.335963, количество — 118. Модуль значения не используется: отрицательные значения не включаются в сумму и счётчик.",
        "conclusion": "Регулярный цикл и два вложенных цикла реализованы. Табличные результаты, минимум, сумма и счётчик проверены на контрольных диапазонах.",
        "tests": [
            ["Часть", "Диапазон и шаг", "Ожидаемый результат"],
            ["1", "x=[0.1;1.5], h=0.1", "min y = 2 при x = 1"],
            ["2", "x=[−2;5], hx=0.7; y=[0;3], hy=0.3", "121 строка таблицы"],
            ["2", "Условие z>0.1", "Сумма 3061.335963; количество 118"],
        ],
    },
    8: {
        "title": "Программная реализация типовых алгоритмов с итеративными циклическими структурами",
        "objective": "Освоить итеративный цикл, в котором условие продолжения зависит от значения, полученного на предыдущем шаге.",
        "general": "Считать натуральное число n и последовательно строить степени пятёрки до нарушения заданного неравенства.",
        "task": "Вариант 15. Дано целое n>1. Получить наибольшее целое i, при котором 5ⁱ<n.",
        "formal": "Инициализировать i=0 и p=1=5⁰. Пока 5p<n, заменить p на 5p и i на i+1. После завершения цикла i является наибольшим целым показателем, для которого 5ⁱ<n. В программе проверка эквивалентно записана как p≤(n−1)/5, чтобы не допускать переполнения при умножении.",
        "algorithm": "Функция Get повторно запрашивает n, пока n≤1. Функция Solve выводит начальную степень, выполняет while с проверкой следующей степени, выводит каждую итерацию и возвращает i. Функция Put выводит искомый показатель.",
        "proof": "Для n=2 ответ 0, поскольку 5⁰=1<2, но 5¹=5 не меньше n. Для n=200 ответ 3: 125<200, 625≥200. Для n=501 ответ 3: 625≥501. Для n=626 ответ 4: 625<626, 3125≥626.",
        "conclusion": "Итеративный поиск реализован целочисленно, без вычисления степени через pow. Повторный ввод обеспечивает ограничение n>1.",
        "tests": [
            ["n", "Степени пятёрки", "Ответ i"],
            ["2", "1<2; 5≥2", "0"],
            ["200", "125<200; 625≥200", "3"],
            ["501", "125<501; 625≥501", "3"],
            ["626", "625<626; 3125≥626", "4"],
        ],
    },
    9: {
        "title": "Обработка статических одномерных массивов: формирование и поиск элементов",
        "objective": "Закрепить объявление и обработку статических одномерных массивов, генерацию случайных целых чисел и поиск элементов по префиксным и суффиксным условиям.",
        "general": "Сформировать массив K[N] из случайных целых чисел в диапазоне [a,b], вывести его с индексами, выполнить анализ и вывести результат.",
        "task": "Вариант 15. Найти седловую точку K[i], которая одновременно является максимумом на префиксе K[0..i] и минимумом на суффиксе K[i..N−1]. Если таких точек нет, найти элемент с минимальной суммой модулей отклонений от этих двух условий.",
        "formal": "leftMax[i]=max(K[0],…,K[i]); rightMin[i]=min(K[i],…,K[N−1]). Седловая точка удовлетворяет K[i]=leftMax[i]=rightMin[i]. Если решения нет, минимизируется D[i]=|K[i]−leftMax[i]|+|K[i]−rightMin[i]|. Размер массива 1≤N≤100. При a>b границы меняются местами.",
        "algorithm": "InputParameters проверяет размер массива через do-while, считывает границы и при необходимости меняет их местами. FillArray формирует элементы по формуле a+(b−a)·rand()/RAND_MAX с фиксированным seed=15. PrintArray выводит значения с индексами. AnalyzeArray строит массив префиксных максимумов слева направо и суффиксных минимумов справа налево, затем ищет все седловые точки; если их нет, выбирает минимальное D[i].",
        "proof": "Для N=15 и диапазона [−10;10] при seed=15 на контрольной платформе Linux/GCC (glibc) массив равен [−2,3,0,−4,9,5,−2,−2,−9,−5,−7,−2,9,4,−3]. Седловых точек нет. Минимальная сумма отклонений равна 7 и достигается первым элементом K[0]=−2: его префиксный максимум равен −2, суффиксный минимум равен −9. Последовательность rand() определяется реализацией стандартной библиотеки, поэтому на Windows значения массива могут отличаться при том же seed; алгоритм анализа от этого не меняется. Для N=1 единственный элемент всегда является седловой точкой. При a=b=7 все элементы равны 7, поэтому каждый индекс является седловой точкой.",
        "conclusion": "Статический массив ограничен 100 элементами; ввод размера проверяется, границы автоматически упорядочиваются. Формирование выполняется без операции остатка %, а алгоритм анализа соответствует определению седловой точки.",
        "tests": [
            ["Тест", "Входные данные", "Проверяемое свойство"],
            ["Минимальный размер", "N=1, a=−5, b=5", "Единственный элемент — седловая точка."],
            ["Средний размер", "N=15, a=−10, b=10", "Седловых точек нет; ближайший элемент K[0]=−2, D=7."],
            ["Максимальный размер", "N=100, a=−100, b=100", "Обработка предельного допустимого размера."],
            ["Одинаковые границы", "N=10, a=b=7", "Все десять элементов равны 7; все позиции — седловые точки."],
            ["Перестановка границ", "N=10, a=10, b=−10", "Границы меняются местами и выводится предупреждение."],
            ["Проверка N", "Сначала N=0, затем N=1", "Некорректный размер отклоняется, ввод повторяется."],
        ],
    },
}


def register_fonts():
    if FONT_PATH.exists():
        pdfmetrics.registerFont(TTFont("ReportSans", str(FONT_PATH)))
    if FONT_BOLD_PATH.exists():
        pdfmetrics.registerFont(TTFont("ReportSans-Bold", str(FONT_BOLD_PATH)))
    if MONO_PATH.exists():
        pdfmetrics.registerFont(TTFont("ReportMono", str(MONO_PATH)))


def image_flowable(path: Path, max_width=175 * mm, max_height=175 * mm):
    picture = Image(str(path))
    scale = min(max_width / picture.imageWidth, max_height / picture.imageHeight)
    picture.drawWidth = picture.imageWidth * scale
    picture.drawHeight = picture.imageHeight * scale
    picture.hAlign = "CENTER"
    return picture


def add_numbered_heading(story, text, style):
    story.append(Paragraph(escape(text), style))
    story.append(Spacer(1, 2 * mm))


def make_styles():
    styles = getSampleStyleSheet()
    sans = "ReportSans" if FONT_PATH.exists() else "Helvetica"
    bold = "ReportSans-Bold" if FONT_BOLD_PATH.exists() else "Helvetica-Bold"
    mono = "ReportMono" if MONO_PATH.exists() else "Courier"

    return {
        "institution": ParagraphStyle(
            "Institution", parent=styles["Normal"], fontName=bold,
            fontSize=10, leading=15, alignment=TA_CENTER, spaceAfter=3 * mm,
        ),
        "cover_title": ParagraphStyle(
            "CoverTitle", parent=styles["Title"], fontName=bold,
            fontSize=16, leading=21, alignment=TA_CENTER,
            spaceBefore=15 * mm, spaceAfter=8 * mm,
        ),
        "cover_work": ParagraphStyle(
            "CoverWork", parent=styles["Normal"], fontName=sans,
            fontSize=12, leading=17, alignment=TA_CENTER,
            spaceAfter=8 * mm,
        ),
        "h1": ParagraphStyle(
            "H1", parent=styles["Heading1"], fontName=bold,
            fontSize=14, leading=18, spaceBefore=5 * mm, spaceAfter=3 * mm,
            keepWithNext=True,
        ),
        "h2": ParagraphStyle(
            "H2", parent=styles["Heading2"], fontName=bold,
            fontSize=11, leading=14, spaceBefore=3 * mm, spaceAfter=2 * mm,
            keepWithNext=True,
        ),
        "body": ParagraphStyle(
            "Body", parent=styles["BodyText"], fontName=sans,
            fontSize=9.5, leading=13.5, alignment=TA_LEFT,
            spaceAfter=3 * mm, allowWidows=0, allowOrphans=0,
        ),
        "small": ParagraphStyle(
            "Small", parent=styles["BodyText"], fontName=sans,
            fontSize=8.5, leading=11.5, spaceAfter=2 * mm,
        ),
        "caption": ParagraphStyle(
            "Caption", parent=styles["BodyText"], fontName=sans,
            fontSize=8.5, leading=11, alignment=TA_CENTER, spaceBefore=1 * mm,
            spaceAfter=3 * mm,
        ),
        "table": ParagraphStyle(
            "TableCell", parent=styles["BodyText"], fontName=sans,
            fontSize=8.2, leading=10.5, spaceAfter=0,
        ),
        "table_header": ParagraphStyle(
            "TableHeader", parent=styles["BodyText"], fontName=bold,
            fontSize=8.2, leading=10.5, textColor=colors.white, spaceAfter=0,
        ),
        "code": ParagraphStyle(
            "CodeListing", parent=styles["Code"], fontName=mono,
            fontSize=7.2, leading=8.5, leftIndent=2 * mm, rightIndent=2 * mm,
            spaceAfter=1 * mm,
        ),
    }


def add_paragraph(story, text, style):
    story.append(Paragraph(escape(text).replace("\n", "<br/>"), style))


def add_section(story, title, text, styles):
    story.append(Paragraph(escape(title), styles["h1"]))
    add_paragraph(story, text, styles["body"])


def add_table(story, data, styles, col_widths=None):
    converted = []
    for row_index, row in enumerate(data):
        cell_style = styles["table_header"] if row_index == 0 else styles["table"]
        converted.append([Paragraph(escape(str(value)), cell_style) for value in row])
    if col_widths is None:
        column_count = len(data[0])
        if column_count == 2:
            col_widths = [45 * mm, 129 * mm]
        elif column_count == 3:
            col_widths = [34 * mm, 55 * mm, 85 * mm]
        elif column_count == 6:
            col_widths = [24 * mm, 24 * mm, 30 * mm, 35 * mm, 30 * mm, 31 * mm]
    table = Table(converted, colWidths=col_widths, repeatRows=1, hAlign="LEFT")
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#274766")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.45, colors.HexColor("#91A2B1")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F1F5F8")]),
    ]))
    story.append(table)
    story.append(Spacer(1, 4 * mm))


def add_picture(story, path, caption, styles):
    if not path.exists():
        raise FileNotFoundError(f"Не найден обязательный рисунок: {path}")
    story.append(Spacer(1, 2 * mm))
    story.append(image_flowable(path))
    story.append(Paragraph(escape(caption), styles["caption"]))


def contains_cpp_comment(source):
    state = "code"
    index = 0
    while index < len(source):
        char = source[index]
        next_char = source[index + 1] if index + 1 < len(source) else ""
        if state == "code":
            if char == '"' :
                state = "string"
            elif char == "'":
                state = "character"
            elif char == "/" and next_char in ("/", "*"):
                return True
        elif state in ("string", "character"):
            if char == "\\":
                index += 1
            elif (state == "string" and char == '"') or (state == "character" and char == "'"):
                state = "code"
        index += 1
    return False


def add_code_appendix(story, lab_number, styles):
    story.append(PageBreak())
    story.append(Paragraph("5. Программный код проекта", styles["h1"]))
    story.append(Paragraph(
        "Ниже приведены исходные файлы именно тех проектов, которые собираются контрольной сборкой. "
        "Листинги даны без встроенных комментариев; назначение процедур раскрыто в описании алгоритма.",
        styles["body"],
    ))
    for relative in SOURCE_FILES[lab_number]:
        file_path = ROOT / relative
        if not file_path.exists():
            raise FileNotFoundError(f"Не найден исходный файл: {relative}")
        source = file_path.read_text(encoding="utf-8")
        if contains_cpp_comment(source):
            raise RuntimeError(f"В исходнике обнаружен комментарий, проверьте файл: {relative}")
        story.append(PageBreak())
        story.append(Paragraph(escape("Листинг — " + relative), styles["h2"]))
        story.append(Preformatted(source.rstrip(), styles["code"], maxLineLength=110))


def add_results(story, lab_number, manifest, styles):
    story.append(PageBreak())
    story.append(Paragraph("6. Результаты выполнения проекта", styles["h1"]))
    story.append(Paragraph(
        "Снимки ниже содержат фактический вывод собранных программ. Для каждого консольного теста "
        "значения были переданы стандартному вводу процесса, запущенного под псевдотерминалом; "
        "для графического приложения снято окно работающего Qt Widgets.",
        styles["body"],
    ))

    records = [item for item in manifest if item["lab"] == lab_number]
    if not records:
        raise RuntimeError(f"Нет снимков для лабораторной работы {lab_number}")
    for record in records:
        story.append(PageBreak())
        story.append(Paragraph(escape(record["label"]), styles["h2"]))
        if record.get("inputs"):
            add_paragraph(story, "Введённые значения: " + " ; ".join(record["inputs"]), styles["small"])
        picture = ROOT / record["image"]
        add_picture(story, picture, record["label"], styles)


def add_cover(story, lab_number, content, styles):
    story.append(Paragraph(
        "МИНИСТЕРСТВО ЦИФРОВОГО РАЗВИТИЯ, СВЯЗИ И МАССОВЫХ КОММУНИКАЦИЙ РФ",
        styles["institution"],
    ))
    story.append(Paragraph(
        "МОСКОВСКИЙ ТЕХНИЧЕСКИЙ УНИВЕРСИТЕТ СВЯЗИ И ИНФОРМАТИКИ",
        styles["institution"],
    ))
    story.append(Spacer(1, 17 * mm))
    story.append(Paragraph(f"ОТЧЁТ ПО ЛАБОРАТОРНОЙ РАБОТЕ № {lab_number}", styles["cover_title"]))
    story.append(Paragraph(escape(content["title"]), styles["cover_work"]))
    story.append(Spacer(1, 16 * mm))

    info = [
        ["Дисциплина:", "Введение в информационные технологии"],
        ["Студент:", "Матвеев Олег Игоревич"],
        ["Группа:", "БКС2601-04"],
        ["Вариант:", "15"],
        ["Преподаватель:", "________________________________________"],
    ]
    cover_table = Table(
        [[Paragraph(escape(a), styles["body"]), Paragraph(escape(b), styles["body"])] for a, b in info],
        colWidths=[42 * mm, 95 * mm],
        hAlign="CENTER",
    )
    cover_table.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 3),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    story.append(cover_table)
    story.append(Spacer(1, 42 * mm))
    story.append(Paragraph("МОСКВА — 2026", styles["institution"]))
    story.append(PageBreak())


def build_report(lab_number, manifest):
    content = CONTENT[lab_number]
    styles = make_styles()
    story = []
    add_cover(story, lab_number, content, styles)

    story.append(Paragraph("1. Цель работы", styles["h1"]))
    add_paragraph(story, content["objective"], styles["body"])

    story.append(Paragraph("2. Общее и индивидуальное задание", styles["h1"]))
    add_paragraph(story, content["general"], styles["body"])
    add_paragraph(story, content["task"], styles["body"])

    story.append(Paragraph("3. Формализация и уточнение задания", styles["h1"]))
    add_paragraph(story, content["formal"], styles["body"])

    story.append(Paragraph("4. Схемы алгоритмов проекта", styles["h1"]))
    add_paragraph(
        story,
        content["algorithm"],
        styles["body"],
    )
    for diagram_path, diagram_caption in DIAGRAMS[lab_number]:
        add_picture(story, ROOT / diagram_path, diagram_caption, styles)

    add_code_appendix(story, lab_number, styles)

    story.append(PageBreak())
    story.append(Paragraph("6.1. Контрольные тесты", styles["h2"]))
    add_table(story, content["tests"], styles)

    add_results(story, lab_number, manifest, styles)

    story.append(PageBreak())
    story.append(Paragraph("7. Доказательство правильности результатов", styles["h1"]))
    add_paragraph(story, content["proof"], styles["body"])

    story.append(Paragraph("8. Заключение", styles["h1"]))
    add_paragraph(story, content["conclusion"], styles["body"])

    story.append(Spacer(1, 4 * mm))
    story.append(Paragraph("Методические указания: лабораторная работа № " + str(lab_number) + ", вариант 15.", styles["small"]))

    output = ROOT / "2" / f"Lab{lab_number}" / f"Отчет_ЛР{lab_number}.pdf"

    def draw_page_number(canvas, doc):
        page = canvas.getPageNumber()
        if page > 1:
            canvas.saveState()
            canvas.setFont("ReportSans" if FONT_PATH.exists() else "Helvetica", 8)
            canvas.setFillColor(colors.HexColor("#555555"))
            canvas.drawRightString(A4[0] - 18 * mm, 11 * mm, str(page))
            canvas.restoreState()

    SimpleDocTemplate(
        str(output),
        pagesize=A4,
        rightMargin=18 * mm,
        leftMargin=18 * mm,
        topMargin=17 * mm,
        bottomMargin=18 * mm,
        title=f"Отчёт по лабораторной работе № {lab_number} — вариант 15",
        author="Матвеев Олег Игоревич",
        subject=content["title"],
    ).build(story, onFirstPage=draw_page_number, onLaterPages=draw_page_number)

    return output


def validate_reports(outputs):
    required_headings = [
        "Цель работы",
        "Общее и индивидуальное задание",
        "Формализация",
        "Схемы алгоритмов",
        "Программный код",
        "Результаты выполнения",
        "Доказательство правильности",
        "Заключение",
    ]
    stale_phrases = [
        "|z| > 0.1",
        "3050.235963",
        "5*i<n",
        "Скриншоты GitVerse не подменялись",
        "Актуализация результатов",
        "не предоставлены",
    ]
    for pdf_path in outputs:
        document = fitz.open(pdf_path)
        if document.page_count < 6:
            raise RuntimeError(f"Слишком короткий отчёт: {pdf_path} ({document.page_count} стр.)")
        text = "\n".join(page.get_text() for page in document)
        lower = text.lower()
        for heading in required_headings:
            if heading.lower() not in lower:
                raise RuntimeError(f"В отчёте {pdf_path.name} отсутствует раздел: {heading}")
        for phrase in stale_phrases:
            if phrase.lower() in lower:
                raise RuntimeError(f"В отчёте {pdf_path.name} обнаружен устаревший фрагмент: {phrase}")
        if "матвеев олег игоревич" not in lower or "бкс2601-04" not in lower or "вариант" not in lower:
            raise RuntimeError(f"Неверная идентификация студента/группы/варианта: {pdf_path.name}")
        if "преподаватель" not in lower:
            raise RuntimeError(f"На титульном листе не найдено поле преподавателя: {pdf_path.name}")
        image_count = sum(len(page.get_images(full=True)) for page in document)
        if image_count < 2:
            raise RuntimeError(f"В отчёте мало встроенных рисунков/скриншотов: {pdf_path.name}")
        document.close()


def create_submission_zip():
    if PACKAGE.exists():
        PACKAGE.unlink()
    readme = (
        "ПАКЕТ ЛАБОРАТОРНЫХ РАБОТ — ВАРИАНТ 15\n\n"
        "В архив включены итоговые PDF, исходные файлы C++, схемы алгоритмов и реальные "
        "снимки контрольных запусков.\n\n"
        "ПЕРЕД ОТПРАВКОЙ:\n"
        "1. Впишите Ф.И.О. преподавателя на титульные листы PDF.\n"
        "2. Выполните обязательные действия в личном GitVerse-репозитории по инструкции "
        "из курса: загрузите папку Students/БКС2601-04/15 и создайте Pull Request "
        "в исходный учебный репозиторий.\n"
        "3. Добавьте реальные скриншоты действий GitVerse в отчёт ЛР1, если их требует "
        "преподаватель. Скриншоты аккаунта не создаются автоматически.\n"
    )
    with zipfile.ZipFile(PACKAGE, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("ПЕРЕД_СДАЧЕЙ.txt", readme)
        for lab_number, sources in SOURCE_FILES.items():
            report = ROOT / "2" / f"Lab{lab_number}" / f"Отчет_ЛР{lab_number}.pdf"
            archive.write(report, arcname=f"Отчёты/Отчет_ЛР{lab_number}.pdf")
            for relative in sources:
                file_path = ROOT / relative
                archive.write(file_path, arcname=f"Исходный_код/{relative.split('/', 1)[1]}")
            for diagram_path, _ in DIAGRAMS[lab_number]:
                diagram = ROOT / diagram_path
                archive.write(diagram, arcname=f"Схемы/ЛР{lab_number}/{diagram.name}")
        for screenshot in sorted(CAPTURE_DIR.glob("*.png")):
            archive.write(screenshot, arcname=f"Скриншоты/{screenshot.name}")


def main():
    register_fonts()
    if not MANIFEST.exists():
        raise FileNotFoundError(f"Сначала выполните скрипт снимков: {MANIFEST}")
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))

    outputs = []
    for lab_number in [1, 3, 4, 5, 6, 7, 8, 9]:
        outputs.append(build_report(lab_number, manifest))

    validate_reports(outputs)

    for lab_number in [1, 3, 4, 5, 6, 7, 8, 9]:
        for old in (ROOT / "2" / f"Lab{lab_number}").glob("Отчет_ЛР*_актуализированный.pdf"):
            old.unlink()

    create_submission_zip()
    print("Созданы и проверены восемь самостоятельных итоговых PDF.")
    print("Создан пакет:", PACKAGE.relative_to(ROOT))
    for output in outputs:
        document = fitz.open(output)
        size = output.stat().st_size
        print(f"{output.relative_to(ROOT)}: {document.page_count} pages, {size} bytes")
        document.close()


if __name__ == "__main__":
    main()
