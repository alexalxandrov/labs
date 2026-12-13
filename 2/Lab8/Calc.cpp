#include <iomanip>
#include <iostream>
#include <iomanip>
#include <iostream>

int solve(int n)
{
    int i = 0;
    int iteration = 0;
    std::cout << "Итерация          i             5*i" << std::endl;
    std::cout << std::setw(9) << iteration << std::setw(14) << i << std::setw(16) << 5LL * i << std::endl;
    while (5LL * (i + 1) < n && iteration < (n - 1) / 5) {
        i++;
        iteration++;
        std::cout << std::setw(9) << iteration << std::setw(14) << i << std::setw(16) << 5LL * i << std::endl;
    }
    return i;
}
