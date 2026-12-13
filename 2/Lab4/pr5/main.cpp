#ifdef win32
#include <windows.h>
#endif
#include <clocale>
#include <cstdlib>
#include <iostream>
#include <iomanip>
double func(double, double);
int main()
{
#ifdef win32
    setlocale(LC_ALL, "Russian");
    SetConsoleOutputCP(CP_UTF8);
    SetConsoleCP(CP_UTF8);
#endif
    double x, y;
    std::cout << "Введите x и y: ";
    std::cin >> x >> y;
    std::cout << std::fixed << std::setprecision(6) << "c = " << func(x, y) << std::endl;
#ifdef win32
    system("pause");
#else
    std::cout << "нажмите любую клавишу для завершения программы";
    char a;
    std::cin >> a;
#endif
    return 0;
}
