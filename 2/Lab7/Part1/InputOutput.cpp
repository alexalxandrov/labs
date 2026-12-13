#include <iostream>
void GetRange(double& a, double& b, double& h)
{
    a = 0.1;
    b = 1.5;
    h = 0.1;
    std::cout << "Вариант 15: x от 0.1 до 1.5, шаг 0.1" << std::endl;
}
void PutMin(double value)
{
    std::cout << "Минимальное значение y = " << value << std::endl;
}
