#include <iostream>
#include <cmath>
#include <limits>
void GetData(double& x, double& a, double& b, int& method)
{
    bool valid = false;
    do {
        std::cout << "Введите x, a (>0), b: ";
        if (std::cin >> x >> a >> b) {
            valid = std::isfinite(x) && std::isfinite(a) && std::isfinite(b) && a > 0;
        } else {
            std::cin.clear();
            std::cin.ignore(std::numeric_limits<std::streamsize>::max(), '\n');
        }
    } while (!valid);
    valid = false;
    do {
        std::cout << "Способ вычисления (1 или 2): ";
        if (std::cin >> method) {
            valid = method == 1 || method == 2;
        } else {
            std::cin.clear();
            std::cin.ignore(std::numeric_limits<std::streamsize>::max(), '\n');
        }
    } while (!valid);
}
void PutResult(double result, int branch, int method)
{
    std::cout << "Способ: " << method << std::endl;
    std::cout << "Ветвь: " << branch << std::endl;
    std::cout << "s = " << result << std::endl;
}
