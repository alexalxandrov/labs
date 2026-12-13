#include <iostream>

int Solve(int n)
{
    int i = 0;
    int power = 1;

    std::cout << "Итерация 0: 5^0 = 1" << std::endl;

    while (power <= (n - 1) / 5 && i < 100)
    {
        power = power * 5;
        i = i + 1;
        std::cout << "Итерация " << i << ": 5^" << i
                  << " = " << power << std::endl;
    }

    return i;
}
