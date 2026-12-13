#include <iostream>
#include <limits>
void Get(int& n)
{
    bool valid = false;
    do {
        std::cout << "Введите целое n > 1: ";
        if (std::cin >> n) valid = n > 1;
        else {
            std::cin.clear();
            std::cin.ignore(std::numeric_limits<std::streamsize>::max(), '\n');
        }
    } while (!valid);
}
void Put(int result)
{
    std::cout << "Наибольшее i, для которого 5^i < n: " << result << std::endl;
}
