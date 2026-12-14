#include <iostream>
const int N_MAX = 100;
void InputParameters(int& n, int& a, int& b)
{
    do
    {
        std::cout << "Введите N от 1 до 100: ";
        std::cin >> n;
    }
    while (n < 1 || n > N_MAX);
    std::cout << "Введите границы a и b: ";
    std::cin >> a >> b;
    if (a > b)
    {
        int temp = a;
        a = b;
        b = temp;
        std::cout << "Границы поменяны местами." << std::endl;
    }
}
void PrintArray(const int k[], int n)
{
    std::cout << "Массив K:" << std::endl;
    int columns = 0;
    for (int i = 0; i < n; i++)
    {
        std::cout << "K[" << i << "] = " << k[i] << "  ";
        columns = columns + 1;
        if (columns == 5)
        {
            std::cout << std::endl;
            columns = 0;
        }
    }
    std::cout << std::endl;
}
