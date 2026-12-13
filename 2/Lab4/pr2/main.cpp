#include <cmath>
#include <iomanip>
#include <iostream>

double func2(double x, double y);

int main()
{
    double x, y;
    std::cout << "Введите x: ";
    if (!(std::cin >> x) || !std::isfinite(x)) {
        std::cerr << "Ошибка: x должно быть конечным числом." << std::endl;
        return 1;
    }
    std::cout << "Введите y: ";
    if (!(std::cin >> y) || !std::isfinite(y)) {
        std::cerr << "Ошибка: y должно быть конечным числом." << std::endl;
        return 1;
    }

    const double c = func2(x, y);
    if (!std::isfinite(c)) {
        std::cerr << "Ошибка: результат вычисления не является конечным числом." << std::endl;
        return 1;
    }

    std::cout << std::fixed << std::setprecision(6) << "c = " << c << std::endl;
    return 0;
}

double func2(double x, double y)
{
    const double pi = std::acos(-1.0);
    return 1.0 / (2.0 * pi) - x * 2500.0 * y * std::fabs(std::cos(x * x * x));
}
