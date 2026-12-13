#include <iostream>
void GetGrid(double& a, double& b, double& h1,
             double& c, double& d, double& h2)
{
    a = -2.0; b = 5.0; h1 = 0.7;
    c = 0.0; d = 3.0; h2 = 0.3;
    std::cout << "Вариант 15: x[-2; 5], шаг 0.7; y[0; 3], шаг 0.3"
              << std::endl;
}
void PutResult(double sum, int count)
{
    std::cout << "Сумма значений z > 0.1: " << sum << std::endl;
    std::cout << "Количество значений z > 0.1: " << count << std::endl;
}
