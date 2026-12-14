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
void func(double x, double y, double& c);
int main()
{
#ifdef win32
    setlocale(LC_ALL, "Russian");
    SetConsoleOutputCP(CP_UTF8);
    SetConsoleCP(CP_UTF8);
#endif
    double x, y, c;
    std::cout << "Введите x и y: ";
    std::cin >> x >> y;
    func(x, y, c);
    std::cout << std::fixed << std::setprecision(6) << "c = " << c << std::endl;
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
    const double pi = 3.141592653589793;
    c = 1.0 / (2.0 * pi) - x * std::sqrt(2500.0 * y)
        * std::fabs(std::cos(x * x * x));
}
