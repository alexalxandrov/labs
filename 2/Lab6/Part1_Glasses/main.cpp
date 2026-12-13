#if defined(_WIN32) && !defined(win32)
#define win32
#endif
#ifdef win32
#include <windows.h>
#endif
#include <clocale>
#include <cstdlib>
#include <iostream>
void GetXY(double&, double&);
bool Resh1(double, double);
bool Resh2(double, double);
bool Resh3(double, double);
void Put(bool, double, double, int);
int main()
{
#ifdef win32
    setlocale(LC_ALL, "Russian");
    SetConsoleOutputCP(CP_UTF8);
    SetConsoleCP(CP_UTF8);
#endif
    double x, y;
    GetXY(x, y);
    Put(Resh1(x, y), x, y, 1);
    Put(Resh2(x, y), x, y, 2);
    Put(Resh3(x, y), x, y, 3);
#ifdef win32
    system("pause");
#else
    std::cout << "нажмите любую клавишу для завершения программы";
    char a;
    std::cin >> a;
#endif
    return 0;
}
