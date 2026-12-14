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
int main()
{
#ifdef win32
    setlocale(LC_ALL, "Russian");
    SetConsoleOutputCP(CP_UTF8);
    SetConsoleCP(CP_UTF8);
#endif
    double x, y, c;
    int k, l, m, n;
    const double pi = 3.141592653589793;
    std::cout << "Введите x и y: ";
    std::cin >> x >> y;
    c = 1.0 / (2.0 * pi) - x * std::sqrt(2500.0 * y)
        * std::fabs(std::cos(x * x * x));
    k = c;
    l = static_cast<int>(c);
    m = std::ceil(c);
    n = std::floor(c);
    std::cout << std::fixed << std::setprecision(6);
    std::cout << "c = " << c << std::endl;
    std::cout << "k = " << k << ", l = " << l
              << ", m = " << m << ", n = " << n << std::endl;
    std::cout << "++k = " << ++k << std::endl;
    std::cout << "l++ = " << l++ << std::endl;
    std::cout << "k после увеличения = " << k << std::endl;
    std::cout << "l после увеличения = " << l << std::endl;
#ifdef win32
    system("pause");
#else
    std::cout << "нажмите любую клавишу для завершения программы";
    char a;
    std::cin >> a;
#endif
    return 0;
}
