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
#else
    std::cout << "Компилятор: " << __VERSION__ << std::endl;
#endif
    std::cout << "Стандарт C++: " << __cplusplus << std::endl;
    std::cout << "Студент: Матвеев О.И., группа БКС2601-04, вариант 15" << std::endl;
#ifdef win32
    system("pause");
#else
    std::cout << "нажмите любую клавишу для завершения программы";
    char a;
    std::cin >> a;
#endif
    return 0;
}
