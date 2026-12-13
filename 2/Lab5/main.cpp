#if defined(_WIN32) && !defined(win32)
#define win32
#endif
#ifdef win32
#include <windows.h>
#endif
#include <clocale>
#include <cstdlib>
#include <iostream>
void GetLengths(double&, double&, double&);
void CompAreas(double, double, double, double&, double&, double&);
void PutAreas(double, double, double);
int main()
{
#ifdef win32
    setlocale(LC_ALL, "Russian");
    SetConsoleOutputCP(CP_UTF8);
    SetConsoleCP(CP_UTF8);
#endif
    double l1, l2, l3, s1, s2, s3;
    GetLengths(l1, l2, l3);
    CompAreas(l1, l2, l3, s1, s2, s3);
    PutAreas(s1, s2, s3);
#ifdef win32
    system("pause");
#else
    std::cout << "нажмите любую клавишу для завершения программы";
    char a;
    std::cin >> a;
#endif
    return 0;
}
