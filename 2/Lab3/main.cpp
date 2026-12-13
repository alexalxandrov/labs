#include <climits>
#include <cmath>
#include <iomanip>
#include <iostream>

int main()
{
    const double pi = std::acos(-1.0);
    double x, y, c;
    int k, l, m, n;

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

    c = 1.0 / (2.0 * pi) - x * 2500.0 * y * std::fabs(std::cos(x * x * x));

    // k и l увеличиваются на единицу, поэтому INT_MAX использовать нельзя.
    if (!std::isfinite(c) || c < INT_MIN || c >= INT_MAX) {
        std::cerr << "Ошибка: результат не помещается в int." << std::endl;
        return 1;
    }

    k = c;
    l = static_cast<int>(c);
    m = static_cast<int>(std::ceil(c));
    n = static_cast<int>(std::floor(c));

    std::cout << std::fixed << std::setprecision(6);
    std::cout << "c = " << c << std::endl;
    std::cout << "k = " << k << std::endl;
    std::cout << "l = " << l << std::endl;
    std::cout << "m = " << m << std::endl;
    std::cout << "n = " << n << std::endl;
    std::cout << "++k = " << ++k << std::endl;
    std::cout << "l++ = " << l++ << std::endl;
    std::cout << "k после = " << k << std::endl;
    std::cout << "l после = " << l << std::endl;
    return 0;
}
