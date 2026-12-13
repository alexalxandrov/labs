# MTUCI Introduction to IT — variant 15

Исправленные исходные файлы лабораторных работ по варианту 15.

## Состав

- `2/Lab1` — консольный проект CMake.
- `2/Lab3` — вычисление выражения и преобразования типов.
- `2/Lab4/pr1`–`pr5` — пять способов реализации пользовательской функции.
- `2/Lab5` — пошаговая детализация вычисления площадей трёх кругов.
- `2/Lab6/Part1_Glasses` — проверка принадлежности точки фигуре; `Part2_Function` — кусочная функция.
- `2/Lab7/Part1` и `Part2` — регулярные циклы.
- `2/Lab8` — поиск максимальной степени пятёрки.
- `2/Lab9` — статический массив и поиск седловых точек.

## Сборка

Используется C++11. Команды выполняются из корня каталога с исходниками.

```sh
cmake -S 2/Lab1 -B build-lab1
cmake --build build-lab1

g++ -std=c++11 2/Lab3/main.cpp -o lab3

g++ -std=c++11 2/Lab4/pr1/main.cpp -o lab4-pr1
g++ -std=c++11 2/Lab4/pr2/main.cpp -o lab4-pr2
g++ -std=c++11 2/Lab4/pr3/main.cpp -o lab4-pr3
g++ -std=c++11 2/Lab4/pr4/main.cpp -o lab4-pr4
g++ -std=c++11 2/Lab4/pr5/main.cpp 2/Lab4/pr5/function.cpp -o lab4-pr5

g++ -std=c++11 2/Lab5/main.cpp 2/Lab5/Calc.cpp 2/Lab5/GetPut.cpp -o lab5
g++ -std=c++11 2/Lab6/Part1_Glasses/main.cpp 2/Lab6/Part1_Glasses/functions.cpp 2/Lab6/Part1_Glasses/input_output.cpp -o lab6-glasses
g++ -std=c++11 2/Lab6/Part2_Function/main.cpp 2/Lab6/Part2_Function/functions.cpp 2/Lab6/Part2_Function/input_output.cpp -o lab6-function
g++ -std=c++11 2/Lab7/Part1/main.cpp 2/Lab7/Part1/Calc.cpp 2/Lab7/Part1/InputOutput.cpp -o lab7-part1
g++ -std=c++11 2/Lab7/Part2/main.cpp 2/Lab7/Part2/Calc.cpp 2/Lab7/Part2/InputOutput.cpp -o lab7-part2
g++ -std=c++11 2/Lab8/main.cpp 2/Lab8/Calc.cpp 2/Lab8/InputOutput.cpp -o lab8
g++ -std=c++11 2/Lab9/main.cpp 2/Lab9/ArrayFunctions.cpp 2/Lab9/InputOutput.cpp -o lab9
```

## Отчёты и доказательства выполнения

Каталог `reports` содержит PDF-отчёты ЛР1 и ЛР3–ЛР9, блок-схемы, иллюстрации консольного вывода (по stdout фактически запущенных бинарных файлов) и журнал контрольных запусков.

## Ограничения комплекта

В предоставленной структуре LMS и наборе исходных лабораторных проектов ЛР2 не обнаружена. Поэтому решение ЛР2 не создавалось по догадке; перед сдачей стоит уточнить у преподавателя, предусмотрена ли она для группы. В ЛР1 оставлено поле преподавателя; ФИО студента и группа требуют сверки с титульными данными курса; действия регистрации, форка и Pull Request на GitVerse не имитировались. Изображения консольного вывода сформированы из фактического stdout собранных и запущенных бинарных файлов; они не являются фотографиями пользовательского рабочего стола или скриншотами окон IDE.
