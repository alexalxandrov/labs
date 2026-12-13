#include <iostream>
#include <cmath>
#include <limits>
void GetRange(double& a, double& b, double& h)
{
    bool valid = false;
    do {
        std::cout << "Введите a, b, h (a <= b, h > 0, интервал не содержит 0): ";
        if (std::cin >> a >> b >> h) valid = std::isfinite(a) && std::isfinite(b) && std::isfinite(h) && a <= b && h > 0 && (a > 0 || b < 0);
        else {
            std::cin.clear();
            std::cin.ignore(std::numeric_limits<std::streamsize>::max(), '\n');
        }
    } while (!valid);
}
void PutMin(double value)
{
    std::cout << "Минимальное значение y = " << value << std::endl;
}
