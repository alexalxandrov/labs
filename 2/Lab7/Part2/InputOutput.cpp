#include <iostream>
#include <limits>
#include <iostream>
#include <limits>

void GetGrid(double& a, double& b, double& h1, double& c, double& d, double& h2)
{
    a = -2;
    b = 5;
    h1 = 0.7;
    c = 0;
    d = 3;
    h2 = 0.3;
    std::cout << "Границы варианта 15: x от -2 до 5, шаг 0.7; y от 0 до 3, шаг 0.3." << std::endl;
}

void PutResult(double sum, int count)
{
    std::cout << "Сумма значений, для которых |z| > 0.1: " << sum << std::endl;
    std::cout << "Количество таких значений: " << count << std::endl;
}
