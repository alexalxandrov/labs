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
    const double pi = std::acos(-1.0);
    double x, y;
    std::cout << "Введите x и y: ";
    std::cin >> x >> y;
    const double c = 1.0 / (2.0 * pi) - x * std::sqrt(2500.0 * y) * std::fabs(std::cos(x * x * x));
    int k = c;
    int l = static_cast<int>(c);
    int m = static_cast<int>(std::ceil(c));
    int n = static_cast<int>(std::floor(c));
    std::cout << std::fixed << std::setprecision(6);
    std::cout << "x = " << x << ", y = " << y << std::endl;
    std::cout << "c = " << c << std::endl;
    std::cout << "k = " << k << ", l = " << l << ", m = " << m << ", n = " << n << std::endl;
    std::cout << "++k = " << ++k << std::endl;
    std::cout << "l++ = " << l++ << std::endl;
    std::cout << "k после выражения = " << k << ", l после выражения = " << l << std::endl;
#ifdef win32
    system("pause");
#else
    std::cout << "нажмите любую клавишу для завершения программы";
    char a;
    std::cin >> a;
#endif
    return 0;
}
