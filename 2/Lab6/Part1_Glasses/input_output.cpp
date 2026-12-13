#include <iostream>
#include <cmath>
#include <limits>
void GetXY(double& x, double& y)
{
    bool valid = false;
    do {
        std::cout << "Введите x и y: ";
        if (std::cin >> x >> y) valid = std::isfinite(x) && std::isfinite(y);
        else {
            std::cin.clear();
            std::cin.ignore(std::numeric_limits<std::streamsize>::max(), '\n');
        }
    } while (!valid);
}
void Put(bool result, double x, double y, int method)
{
    std::cout << "Метод " << method << ": точка (" << x << ", " << y << ") ";
    if (result) std::cout << "принадлежит дедушкиным очкам" << std::endl;
    else std::cout << "не принадлежит дедушкиным очкам" << std::endl;
}
