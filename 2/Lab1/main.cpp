#if defined(_WIN32) && !defined(win32)
#define win32
#endif
#ifdef win32
#include <windows.h>
#endif
#include <clocale>
#include <cstdlib>
#include <iostream>
int main()
{
#ifdef win32
    setlocale(LC_ALL, "Russian");
    SetConsoleOutputCP(CP_UTF8);
    SetConsoleCP(CP_UTF8);
#endif
    std::cout << "Hello, экосистема C++!" << std::endl;
#ifdef _MSC_VER
    std::cout << "Компилятор: MSVC " << _MSC_VER << std::endl;
#elif defined(__clang__)
    std::cout << "Компилятор: Clang " << __clang_version__ << std::endl;
#elif defined(__GNUC__)
    std::cout << "Компилятор: GCC " << __VERSION__ << std::endl;
#else
    std::cout << "Компилятор: неизвестный" << std::endl;
#endif
#ifdef _MSVC_LANG
    std::cout << "Стандарт C++: " << _MSVC_LANG << std::endl;
#else
    std::cout << "Стандарт C++: " << __cplusplus << std::endl;
#endif
    std::cout << "Студент: Матвеев Олег Игоревич, группа БКС2601-04, вариант 15" << std::endl;
#ifdef win32
    system("pause");
#else
    std::cout << "нажмите любую клавишу для завершения программы";
    char a;
    std::cin >> a;
#endif
    return 0;
}
