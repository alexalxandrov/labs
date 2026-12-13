#if defined(_WIN32) && !defined(win32)
#define win32
#endif
#ifdef win32
#include <windows.h>
#endif
#include <clocale>
#include <cstdlib>
#include <iostream>
void GetGrid(double&, double&, double&, double&, double&, double&);
void RegCikl2(double, double, double, double, double, double, double&, int&);
void PutResult(double, int);
int main()
{
#ifdef win32
    setlocale(LC_ALL, "Russian");
    SetConsoleOutputCP(CP_UTF8);
    SetConsoleCP(CP_UTF8);
#endif
    double a, b, h1, c, d, h2, sum;
    int count;
    GetGrid(a, b, h1, c, d, h2);
    RegCikl2(a, b, h1, c, d, h2, sum, count);
    PutResult(sum, count);
#ifdef win32
    system("pause");
#else
    std::cout << "нажмите любую клавишу для завершения программы";
    char ch;
    std::cin >> ch;
#endif
    return 0;
}
