#include <cmath>
#include <iomanip>
#include <iostream>
#include <limits>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <limits>

bool GetData(double& x, double& a, double& b, int& choice)
{
    while (true) {
        std::cout << "Введите x, a и b: ";
        if (std::cin >> x >> a >> b) {
            if (std::isfinite(x) && std::isfinite(a) && std::isfinite(b) && a > 0.0) {
                break;
            }
            std::cout << "Все значения должны быть конечными, a должно быть больше нуля."
                      << std::endl;
        } else {
            if (std::cin.eof()) {
                return false;
            }
            std::cout << "Ошибка ввода. Повторите попытку." << std::endl;
        }

        std::cin.clear();
        std::cin.ignore(std::numeric_limits<std::streamsize>::max(), '\n');
    }

    std::cout << "Способ решения (1 или 2): ";
    while (!(std::cin >> choice) || (choice != 1 && choice != 2)) {
        if (std::cin.eof()) {
            return false;
        }
        std::cin.clear();
        std::cin.ignore(std::numeric_limits<std::streamsize>::max(), '\n');
        std::cout << "Введите 1 или 2: ";
    }

    return true;
}

void PutResult(double s, int branch, int choice)
{
    std::cout << std::fixed << std::setprecision(8);
    std::cout << "Способ решения: " << choice << std::endl;
    std::cout << "Номер ветви: " << branch << std::endl;
    std::cout << "s = " << s << std::endl;
}
