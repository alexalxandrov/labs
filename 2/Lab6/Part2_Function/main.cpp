#if defined(_WIN32) && !defined(win32)
#define win32
#endif
#ifdef win32
#include <windows.h>
#endif
#include <clocale>
#include <cstdlib>
#include <iostream>
void GetData(double&, double&, double&, int&);
double Razv(double, double, double, int&);
double Razm(double, double, double, int&);
void PutResult(double, int, int);
void Execute(double, double, double, int, double&, int&);
int main()
{
#ifdef win32
    setlocale(LC_ALL, "Russian");
    SetConsoleOutputCP(CP_UTF8);
    SetConsoleCP(CP_UTF8);
#endif
    double x, a, b, result;
    int method, branch;
    GetData(x, a, b, method);
    Execute(x, a, b, method, result, branch);
    PutResult(result, branch, method);
#ifdef win32
    system("pause");
#else
    std::cout << "нажмите любую клавишу для завершения программы";
    char ch;
    std::cin >> ch;
#endif
    return 0;
}
