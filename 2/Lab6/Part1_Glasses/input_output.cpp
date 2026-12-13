#include <iostream>
void GetXY(double& x, double& y)
{
    std::cout << "Введите координаты точки x и y: ";
    std::cin >> x >> y;
}
void Put(bool result, double x, double y, int method)
{
    std::cout << "Метод " << method << ": точка (" << x << ", " << y << ") ";
    if (result)
        std::cout << "принадлежит дедушкиным очкам" << std::endl;
    else
        std::cout << "не принадлежит дедушкиным очкам" << std::endl;
}
