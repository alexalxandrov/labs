set -e
mkdir -p build
cmake -S 2/Lab1 -B build/lab1
cmake --build build/lab1
g++ -std=c++11 -Wall -Wextra -pedantic 2/Lab3/main.cpp -o build/lab3
for n in 1 2 3 4; do g++ -std=c++11 -Wall -Wextra -pedantic 2/Lab4/pr$n/main.cpp -o build/lab4-pr$n; done
g++ -std=c++11 -Wall -Wextra -pedantic 2/Lab4/pr5/main.cpp 2/Lab4/pr5/function.cpp -o build/lab4-pr5
g++ -std=c++11 -Wall -Wextra -pedantic 2/Lab5/main.cpp 2/Lab5/Calc.cpp 2/Lab5/GetPut.cpp -o build/lab5
g++ -std=c++11 -Wall -Wextra -pedantic 2/Lab6/Part1_Glasses/main.cpp 2/Lab6/Part1_Glasses/functions.cpp 2/Lab6/Part1_Glasses/input_output.cpp -o build/lab6-glasses
g++ -std=c++11 -Wall -Wextra -pedantic 2/Lab6/Part2_Function/main.cpp 2/Lab6/Part2_Function/functions.cpp 2/Lab6/Part2_Function/input_output.cpp -o build/lab6-function
g++ -std=c++11 -Wall -Wextra -pedantic 2/Lab7/Part1/main.cpp 2/Lab7/Part1/Calc.cpp 2/Lab7/Part1/InputOutput.cpp -o build/lab7-part1
g++ -std=c++11 -Wall -Wextra -pedantic 2/Lab7/Part2/main.cpp 2/Lab7/Part2/Calc.cpp 2/Lab7/Part2/InputOutput.cpp -o build/lab7-part2
g++ -std=c++11 -Wall -Wextra -pedantic 2/Lab8/main.cpp 2/Lab8/Calc.cpp 2/Lab8/InputOutput.cpp -o build/lab8
g++ -std=c++11 -Wall -Wextra -pedantic 2/Lab9/main.cpp 2/Lab9/ArrayFunctions.cpp 2/Lab9/InputOutput.cpp -o build/lab9
