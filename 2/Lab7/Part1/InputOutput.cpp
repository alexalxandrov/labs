#include <cmath>
#include <iostream>
#include <limits>
#include <cmath>
#include <iostream>
#include <limits>

bool GetRange(double& a, double& b, double& h)
{
    while (true) {
        std::cout << "Введите a (> 0): ";
        if (std::cin >> a) {
            if (std::isfinite(a) && a > 0.0) {
                break;
            }
            std::cout << "a должно быть конечным положительным числом." << std::endl;
        } else {
            if (std::cin.eof()) return false;
            std::cout << "Ошибка ввода." << std::endl;
        }
        std::cin.clear();
        std::cin.ignore(std::numeric_limits<std::streamsize>::max(), '\n');
    }

    while (true) {
        std::cout << "Введите b (b >= a): ";
        if (std::cin >> b) {
            if (std::isfinite(b) && b >= a) {
                break;
            }
            std::cout << "b должно быть конечным числом не меньше a." << std::endl;
        } else {
            if (std::cin.eof()) return false;
            std::cout << "Ошибка ввода." << std::endl;
        }
        std::cin.clear();
        std::cin.ignore(std::numeric_limits<std::streamsize>::max(), '\n');
    }

    while (true) {
        std::cout << "Введите h (> 0): ";
        if (std::cin >> h) {
            if (std::isfinite(h) && h > 0.0) {
                return true;
            }
            std::cout << "h должно быть конечным положительным числом." << std::endl;
        } else {
            if (std::cin.eof()) return false;
            std::cout << "Ошибка ввода." << std::endl;
        }
        std::cin.clear();
        std::cin.ignore(std::numeric_limits<std::streamsize>::max(), '\n');
    }
}

void PutMin(double yMin)
{
    std::cout << "Наименьшее значение: " << yMin << std::endl;
}
