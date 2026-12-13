#include <cmath>
#include <iomanip>
#include <iostream>
#include <cmath>
#include <iomanip>
#include <iostream>

double func(double x)
{
    return x + 1.0 / x;
}

bool RegCikl(double a, double b, double h, double& yMin)
{
    if (!std::isfinite(a) || !std::isfinite(b) || !std::isfinite(h) ||
        a <= 0.0 || b < a || h <= 0.0) {
        return false;
    }

    const double number = (b - a) / h;
    if (!std::isfinite(number) || number < 0.0 || number > 1000000.0) {
        return false;
    }

    // Небольшая поправка учитывает округление десятичных дробей.
    const int count = static_cast<int>(number + 0.000000001) + 1;

    yMin = func(a);
    std::cout << std::fixed << std::setprecision(4);
    std::cout << "       x              y" << std::endl;

    for (int i = 0; i < count; i++) {
        double x = a + i * h;
        if (x > b) {
            if (x - b < 0.000000001) {
                x = b;
            } else {
                break;
            }
        }

        const double y = func(x);
        if (!std::isfinite(y)) {
            return false;
        }

        if (y < yMin) {
            yMin = y;
        }

        std::cout << std::setw(10) << x << std::setw(15) << y << std::endl;
    }

    return std::isfinite(yMin);
}
