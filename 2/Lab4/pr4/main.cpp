#include <cmath>
#include <iomanip>
#include <iostream>

void func4();
double x, y, c;

int main()
{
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

    func4();
    if (!std::isfinite(c)) {
        std::cerr << "Ошибка: результат вычисления не является конечным числом." << std::endl;
        return 1;
    }

    std::cout << std::fixed << std::setprecision(6) << "c = " << c << std::endl;
    return 0;
}

void func4()
{
    const double pi = std::acos(-1.0);
    c = 1.0 / (2.0 * pi) - x * 2500.0 * y * std::fabs(std::cos(x * x * x));
}
