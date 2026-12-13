#include <iostream>
void GetRange(double& a, double& b, double& h)
{
    std::cout << "Введите a, b, h: ";
    std::cin >> a >> b >> h;
}
void PutMin(double value)
{
    std::cout << "Минимальное значение y = " << value << std::endl;
}
