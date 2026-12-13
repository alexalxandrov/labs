#include <iostream>
#include <limits>
const int N_MAX = 100;
void InputParameters(int& n, int& a, int& b)
{
    do {
        std::cout << "Введите N от 1 до 100: ";
        if (!(std::cin >> n)) {
            std::cin.clear();
            std::cin.ignore(std::numeric_limits<std::streamsize>::max(), '\n');
            n = 0;
        }
    } while (n < 1 || n > N_MAX);
    bool valid = false;
    do {
        std::cout << "Введите a и b: ";
        if (std::cin >> a >> b) valid = true;
        else {
            std::cin.clear();
            std::cin.ignore(std::numeric_limits<std::streamsize>::max(), '\n');
        }
    } while (!valid);
    if (a > b) {
        int t = a;
        a = b;
        b = t;
        std::cout << "Границы поменяны местами." << std::endl;
    }
}
void PrintArray(const int k[], int n)
{
    std::cout << "Массив K:" << std::endl;
    for (int i = 0; i < n; i++) std::cout << "K[" << i << "]=" << k[i] << ((i + 1) % 5 == 0 ? "\n" : "  ");
    std::cout << std::endl;
}
