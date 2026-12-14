#include <iomanip>
#include <iostream>

void GetGrid(double& a, double& b, double& h1,
             double& c, double& d, double& h2)
{
    std::cout << "Введите начало отрезка x: ";
    std::cin >> a;
    std::cout << "Введите конец отрезка x: ";
    std::cin >> b;
    std::cout << "Введите шаг x: ";
    std::cin >> h1;

    std::cout << "Введите начало отрезка y: ";
    std::cin >> c;
    std::cout << "Введите конец отрезка y: ";
    std::cin >> d;
    std::cout << "Введите шаг y: ";
    std::cin >> h2;
}

void PutResult(double sum, int count)
{
    std::cout << std::fixed << std::setprecision(6);
    std::cout << "Сумма значений z > 0.1: " << sum << std::endl;
    std::cout << "Количество значений z > 0.1: " << count << std::endl;
}
