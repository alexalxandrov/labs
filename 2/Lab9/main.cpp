#if defined(_WIN32) && !defined(win32)
#define win32
#endif
#ifdef win32
#include <windows.h>
#endif
#include <clocale>
#include <cstdlib>
#include <iostream>
const int N_MAX = 100;
void InputParameters(int&, int&, int&);
void FillArray(int[], int, int, int);
void PrintArray(const int[], int);
void AnalyzeArray(const int[], int);
int main()
{
#ifdef win32
    setlocale(LC_ALL, "Russian");
    SetConsoleOutputCP(CP_UTF8);
    SetConsoleCP(CP_UTF8);
#endif
    int n, a, b;
    int k[N_MAX];
    InputParameters(n, a, b);
    FillArray(k, n, a, b);
    PrintArray(k, n);
    AnalyzeArray(k, n);
#ifdef win32
    system("pause");
#else
    std::cout << "нажмите любую клавишу для завершения программы";
    char ch;
    std::cin >> ch;
#endif
    return 0;
}
