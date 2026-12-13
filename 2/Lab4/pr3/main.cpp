#if defined(_WIN32) && !defined(win32)
#define win32
#endif
#ifdef win32
#include <windows.h>
#endif
#include <clocale>
#include <cstdlib>
#include <iostream>
#include <cmath>
#include <iomanip>
void func(double, double, double&);
int main()
{
#ifdef win32
    setlocale(LC_ALL, "Russian");
    SetConsoleOutputCP(CP_UTF8);
    SetConsoleCP(CP_UTF8);
#endif
    double x, y, c;
    std::cout << "Введите x и y (y >= 0): ";
    if (std::cin >> x >> y && std::isfinite(x) && std::isfinite(y) && y >= 0) {
        func(x, y, c);
        if (std::isfinite(c)) std::cout << std::fixed << std::setprecision(6) << "c = " << c << std::endl;
        else std::cout << "Результат не является конечным числом." << std::endl;
    } else {
        std::cout << "Ошибка ввода: требуется конечное x и y >= 0." << std::endl;
    }
#ifdef win32
    system("pause");
#else
    std::cout << "нажмите любую клавишу для завершения программы";
    char a;
    std::cin >> a;
#endif
    return 0;
}
void func(double x, double y, double& c)
{
    const double pi = std::acos(-1.0);
    c = 1.0 / (2.0 * pi) - x * std::sqrt(2500.0 * y) * std::fabs(std::cos(x * x * x));
}
