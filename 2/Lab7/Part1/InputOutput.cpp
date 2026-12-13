#include <iostream>

void GetRange(double& a, double& b, double& h)
{
    std::cout << "Введите начало отрезка a: ";
    std::cin >> a;
    std::cout << "Введите конец отрезка b: ";
    std::cin >> b;
    std::cout << "Введите шаг h: ";
    std::cin >> h;
}

void PutMin(double value)
{
    std::cout << "Минимальное значение y = " << value << std::endl;
}
