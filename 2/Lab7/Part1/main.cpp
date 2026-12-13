#if defined(_WIN32) && !defined(win32)
#define win32
#endif
#ifdef win32
#include <windows.h>
#endif
#include <clocale>
#include <cstdlib>
#include <iostream>
void GetRange(double&, double&, double&);
void RegCikl(double, double, double, double&);
void PutMin(double);
int main()
{
#ifdef win32
    setlocale(LC_ALL, "Russian");
    SetConsoleOutputCP(CP_UTF8);
    SetConsoleCP(CP_UTF8);
#endif
    double a, b, h, minimum;
    GetRange(a, b, h);
    RegCikl(a, b, h, minimum);
    PutMin(minimum);
#ifdef win32
    system("pause");
#else
    std::cout << "нажмите любую клавишу для завершения программы";
    char ch;
    std::cin >> ch;
#endif
    return 0;
}
