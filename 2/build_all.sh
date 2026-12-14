#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p build
cmake -S Lab1 -B build/lab1-cmake
cmake --build build/lab1-cmake
g++ -std=c++11 -Wall -Wextra -pedantic Lab3/main.cpp -o build/lab3
for n in 1 2 3 4; do
    g++ -std=c++11 -Wall -Wextra -pedantic "Lab4/pr$n/main.cpp" -o "build/lab4-pr$n"
done
g++ -std=c++11 -Wall -Wextra -pedantic Lab4/pr5/main.cpp Lab4/pr5/function.cpp -o build/lab4-pr5
g++ -std=c++11 -Wall -Wextra -pedantic Lab5/main.cpp Lab5/Calc.cpp Lab5/GetPut.cpp -o build/lab5
g++ -std=c++11 -Wall -Wextra -pedantic Lab6/Part1_Glasses/main.cpp Lab6/Part1_Glasses/functions.cpp Lab6/Part1_Glasses/input_output.cpp -o build/lab6-glasses
g++ -std=c++11 -Wall -Wextra -pedantic Lab6/Part2_Function/main.cpp Lab6/Part2_Function/functions.cpp Lab6/Part2_Function/input_output.cpp -o build/lab6-function
g++ -std=c++11 -Wall -Wextra -pedantic Lab7/Part1/main.cpp Lab7/Part1/Calc.cpp Lab7/Part1/InputOutput.cpp -o build/lab7-part1
g++ -std=c++11 -Wall -Wextra -pedantic Lab7/Part2/main.cpp Lab7/Part2/Calc.cpp Lab7/Part2/InputOutput.cpp -o build/lab7-part2
g++ -std=c++11 -Wall -Wextra -pedantic Lab8/main.cpp Lab8/Calc.cpp Lab8/InputOutput.cpp -o build/lab8
g++ -std=c++11 -Wall -Wextra -pedantic Lab9/main.cpp Lab9/ArrayFunctions.cpp Lab9/InputOutput.cpp -o build/lab9
if command -v qmake >/dev/null 2>&1; then
    mkdir -p build/qtcreator
    cd build/qtcreator
    qmake ../../Lab1/QtCreator/HelloQtCreator.pro
    make -j2
    cd ../..
else
    echo "Qt Creator target skipped: install Qt 5 development tools to build it."
fi
printf '\nAll available variant 15 projects built successfully.\n'
