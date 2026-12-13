#include <iomanip>
#include <iostream>
#include <limits>
constexpr int N_MAX = 100;

bool inputParameters(int& N, int& a, int& b)
{
    bool correctN = false;
    do {
        std::cout << "Введите N от 1 до " << N_MAX << ": ";
        if (std::cin >> N) {
            if (N >= 1 && N <= N_MAX) {
                correctN = true;
            } else {
                std::cout << "N должно находиться в диапазоне от 1 до "
                          << N_MAX << "." << std::endl;
            }
        } else {
            if (std::cin.eof()) {
                return false;
            }
            std::cin.clear();
            std::cin.ignore(std::numeric_limits<std::streamsize>::max(), '\n');
            std::cout << "Ошибка ввода N." << std::endl;
        }
    } while (!correctN);

    while (true) {
        std::cout << "Введите a: ";
        if (std::cin >> a) {
            break;
        }
        if (std::cin.eof()) return false;
        std::cin.clear();
        std::cin.ignore(std::numeric_limits<std::streamsize>::max(), '\n');
        std::cout << "Введите целое число." << std::endl;
    }

    while (true) {
        std::cout << "Введите b: ";
        if (std::cin >> b) {
            break;
        }
        if (std::cin.eof()) return false;
        std::cin.clear();
        std::cin.ignore(std::numeric_limits<std::streamsize>::max(), '\n');
        std::cout << "Введите целое число." << std::endl;
    }

    if (a > b) {
        const int temp = a;
        a = b;
        b = temp;
        std::cout << "Границы поменяны местами." << std::endl;
    }

    return true;
}

void printArray(const int K[], int N)
{
    if (K == nullptr || N < 1 || N > N_MAX) {
        std::cerr << "Невозможно вывести массив: неверный размер." << std::endl;
        return;
    }

    std::cout << "Исходный массив:" << std::endl;
    for (int i = 0; i < N; i++) {
        std::cout << "K[" << std::setw(2) << i << "] = " << std::setw(6) << K[i] << "  ";
        if ((i + 1) % 5 == 0) std::cout << std::endl;
    }
    if (N % 5 != 0) std::cout << std::endl;
}
