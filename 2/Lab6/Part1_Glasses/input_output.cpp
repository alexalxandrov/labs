#include <cmath>
#include <iomanip>
#include <iostream>
#include <limits>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <limits>

bool GetXY(double& x, double& y)
{
    while (true) {
        std::cout << "Введите x и y: ";
        if (std::cin >> x >> y && std::isfinite(x) && std::isfinite(y)) {
            return true;
        }

        if (std::cin.eof()) {
            return false;
        }

        std::cin.clear();
        std::cin.ignore(std::numeric_limits<std::streamsize>::max(), '\n');
        std::cout << "Нужно ввести два конечных числа. Попробуйте ещё раз." << std::endl;
    }
}

void Put(bool result, double x, double y, int number)
{
    std::cout << std::fixed << std::setprecision(3);
    std::cout << "Метод " << number << ": точка (" << x << ", " << y << ") ";
    if (result) {
        std::cout << "попала в фигуру" << std::endl;
    } else {
        std::cout << "не попала в фигуру" << std::endl;
    }
}
