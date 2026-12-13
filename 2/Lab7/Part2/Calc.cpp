#include <cmath>
#include <iomanip>
#include <iostream>
#include <cmath>
#include <iomanip>
#include <iostream>

double f(double x, double y)
{
    if (x >= -1 && x <= 4 && y >= 1 && y <= 2) {
        return std::sin(x * x * x) * std::sin(x * x * x) + y;
    }
    if (x > -2 && x < -1 && y > 0 && y < 1) {
        return x - 3 + y;
    }
    return std::exp(x);
}

bool RegCikl2(double a, double b, double h1, double c, double d, double h2,
              double& sum, int& count)
{
    if (!std::isfinite(a) || !std::isfinite(b) || !std::isfinite(h1) ||
        !std::isfinite(c) || !std::isfinite(d) || !std::isfinite(h2) ||
        b < a || d < c || h1 <= 0.0 || h2 <= 0.0) {
        return false;
    }

    const double pointsX = (b - a) / h1;
    const double pointsY = (d - c) / h2;
    if (!std::isfinite(pointsX) || !std::isfinite(pointsY) ||
        pointsX < 0.0 || pointsY < 0.0 ||
        pointsX > 1000000.0 || pointsY > 1000000.0) {
        return false;
    }

    // Поправка учитывает округление десятичных шагов.
    const int countX = static_cast<int>(pointsX + 0.000000001) + 1;
    const int countY = static_cast<int>(pointsY + 0.000000001) + 1;

    // Ограничиваем размер таблицы, чтобы программа не выполняла слишком много циклов.
    if (countX > 1000000 / countY) {
        return false;
    }

    sum = 0.0;
    count = 0;
    std::cout << std::fixed << std::setprecision(4);
    std::cout << "       x          y          z" << std::endl;

    for (int i = 0; i < countX; i++) {
        double x = a + i * h1;
        if (x > b) {
            if (x - b < 0.000000001) {
                x = b;
            } else {
                break;
            }
        }

        for (int j = 0; j < countY; j++) {
            double y = c + j * h2;
            if (y > d) {
                if (y - d < 0.000000001) {
                    y = d;
                } else {
                    break;
                }
            }

            const double z = f(x, y);
            if (!std::isfinite(z)) {
                return false;
            }

            if (std::fabs(z) > 0.1) {
                sum += z;
                count++;
            }

            std::cout << std::setw(10) << x << std::setw(10) << y
                      << std::setw(12) << z << std::endl;
        }
    }

    return std::isfinite(sum);
}
