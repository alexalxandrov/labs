#include <iostream>
void Get(int& n)
{
    do
    {
        std::cout << "Введите целое n > 1: ";
        std::cin >> n;
    }
    while (n <= 1);
}
void Put(int result)
{
    std::cout << "Наибольшее i, для которого 5^i < n: "
              << result << std::endl;
}
