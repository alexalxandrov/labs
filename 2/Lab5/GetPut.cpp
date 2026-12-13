#include <cmath>
#include <iomanip>
#include <iostream>
#include <limits>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <limits>

bool GetLengths(double& L1, double& L2, double& L3)
{
    while (true) {
        std::cout << "Введите три положительные длины: ";
        if (!(std::cin >> L1 >> L2 >> L3)) {
            if (std::cin.eof()) {
                return false;
            }
            std::cin.clear();
            std::cin.ignore(std::numeric_limits<std::streamsize>::max(), '\n');
            std::cout << "Ошибка ввода. Повторите ввод." << std::endl;
            continue;
        }

        if (std::isfinite(L1) && std::isfinite(L2) && std::isfinite(L3) &&
            L1 > 0.0 && L2 > 0.0 && L3 > 0.0) {
            return true;
        }

        std::cout << "Все длины должны быть конечными числами больше нуля." << std::endl;
    }
}

void PutAreas(double S1, double S2, double S3)
{
    std::cout << std::fixed << std::setprecision(6);
    std::cout << "S1 = " << S1 << std::endl;
    std::cout << "S2 = " << S2 << std::endl;
    std::cout << "S3 = " << S3 << std::endl;
}
