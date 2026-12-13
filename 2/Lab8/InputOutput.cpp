#include <iostream>
#include <limits>
#include <iostream>
#include <limits>

bool Get(int& n)
{
    while (true) {
        std::cout << "Введите целое n > 1: ";
        if (std::cin >> n) {
            if (n > 1) {
                return true;
            }
            std::cout << "Число должно быть больше 1." << std::endl;
        } else {
            if (std::cin.eof()) {
                return false;
            }
            std::cout << "Ошибка ввода." << std::endl;
        }

        std::cin.clear();
        std::cin.ignore(std::numeric_limits<std::streamsize>::max(), '\n');
    }
}

void Put(int result)
{
    std::cout << "Наибольшее неотрицательное i, для которого 5*i < n: "
              << result << std::endl;
}
